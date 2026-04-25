import logging
import time
from bs4 import BeautifulSoup
import pandas as pd
import requests
import os
import re

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def extract_tables(html_content):
    soup = BeautifulSoup(html_content, 'html.parser')
    
    tables = soup.find_all('table')
    extracted_data = []
    
    for table in tables:
        titles = []
        
        # 查找紧挨着表格前面的标签
        prev_sibling = table.find_previous_sibling()
        
        if prev_sibling and prev_sibling.name == 'h3':
            # 如果紧挨着的是h3标签
            h3_text = prev_sibling.text.strip()
            titles.append(('h3', h3_text))
            
            # 查找前面最近的h2标签
            prev_h2 = prev_sibling.find_previous('h2')
            if prev_h2:
                h2_text = prev_h2.text.strip()
                titles.insert(0, ('h2', h2_text))
        elif prev_sibling and prev_sibling.name == 'h2':
            # 如果紧挨着的是h2标签
            h2_text = prev_sibling.text.strip()
            titles.append(('h2', h2_text))
        
        # 提取表头和数据
        headers = [th.text.strip() for th in table.find_all('th')]
        data = []
        for row in table.find_all('tr'):
            cells = row.find_all('td')
            if cells:
                data.append([cell.text.strip() for cell in cells])
        
        # 创建DataFrame
        df = pd.DataFrame(data, columns=headers)
        df['source_type'] = type  # 添加source_type列
        
        extracted_data.append((titles, df))
    
    return extracted_data

def compare_titles(titles1, titles2):
    """比较两个标题列表是否相同"""
    if len(titles1) != len(titles2):
        return False
    
    for (level1, text1), (level2, text2) in zip(titles1, titles2):
        if level1 != level2 or text1 != text2:
            return False
    
    return True

def escape_markdown(text):
    """转义Markdown特殊字符"""
    escape_chars = r'<>|'
    return re.sub(f'([{re.escape(escape_chars)}])', r'\\\1', str(text))

def df_to_markdown(df):
    """将DataFrame转换为Markdown表格格式，并转义特殊字符"""
    markdown = "| " + " | ".join(escape_markdown(col) for col in df.columns) + " |\n"
    markdown += "| " + " | ".join(["---" for _ in df.columns]) + " |\n"
    
    for _, row in df.iterrows():
        markdown += "| " + " | ".join(escape_markdown(value) for value in row) + " |\n"
    
    return markdown

types = ["tiny", "small", "normal", "big", "huge"]
base_url = "https://pit-ray.github.io/win-vind/cheat_sheet/defaults/"

all_extracted_data = []
total_original_rows = 0

def get_url_content(url, max_retries=3):
    for attempt in range(max_retries):
        try:
            response = requests.get(url)
            response.raise_for_status()  # 如果状态码不是200，将引发HTTPError异常
            return response.text
        except requests.RequestException as e:
            logging.error(f"尝试 {attempt + 1}/{max_retries} 获取URL时出错: {url}")
            logging.error(str(e))
            if attempt < max_retries - 1:
                logging.info("等待10秒后重试...")
                time.sleep(10)
            else:
                logging.error(f"在 {max_retries} 次尝试后仍无法获取URL: {url}")
                raise

for type in types:
    url = base_url + type
    logging.info(f"正在处理URL: {url}")
    
    try:
        html_content = get_url_content(url)
        tables = extract_tables(html_content)
        
        # 合并或添加新表格
        for titles, df in tables:
            # 添加新列 'source_type'
            df['source_type'] = type
            
            # 统计原始行数
            total_original_rows += len(df)
            
            merged = False
            for i, (existing_titles, existing_df) in enumerate(all_extracted_data):
                if compare_titles(titles, existing_titles):
                    # 合并表格时保留 'source_type' 列
                    all_extracted_data[i] = (existing_titles, pd.concat([existing_df, df], ignore_index=True))
                    merged = True
                    break
            
            if not merged:
                all_extracted_data.append((titles, df))
        
        logging.info(f"从 {url} 提取了 {len(tables)} 个表格")
        
    except Exception as e:
        logging.error(f"处理URL时出错: {url}")
        logging.error(str(e))
    
    # 在每个URL之间添加20秒的时间间隔
    if type != types[-1]:  # 如果不是最后一个URL
        logging.info("等待20秒...")
        time.sleep(20)

logging.info(f"所有URL处理完成，共合并得到 {len(all_extracted_data)} 个表格")

# 计算合并后的总行数
total_merged_rows = sum(len(df) for _, df in all_extracted_data)

logging.info(f"原始表格总行数: {total_original_rows}")
logging.info(f"合并后总行数: {total_merged_rows}")

if total_original_rows == total_merged_rows:
    logging.info("数据完整性检查通过：所有数据都已成功合并")
else:
    logging.warning(f"数据完整性检查失败：原始数据行数 ({total_original_rows}) 与合并后行数 ({total_merged_rows}) 不匹配")

# 创建一个字典来存储按h2分组的数据
h2_grouped_data = {}

for titles, df in all_extracted_data:
    h2_title = next((text for level, text in titles if level == 'h2'), None)
    if h2_title:
        if h2_title not in h2_grouped_data:
            h2_grouped_data[h2_title] = []
        h2_grouped_data[h2_title].append((titles, df))

# 获取脚本所在的目录
script_dir = os.path.dirname(os.path.abspath(__file__))

# 创建输出目录
output_dir = os.path.join(script_dir, "output_md_files")
os.makedirs(output_dir, exist_ok=True)

# 为每个h2标题创建一个md文件
for h2_title, data_list in h2_grouped_data.items():
    # 创建一个有效的文件名
    filename = "".join(x for x in h2_title if x.isalnum() or x in [' ', '-', '_']).rstrip()
    filename = filename.replace(' ', '_') + '.md'
    filepath = os.path.join(output_dir, filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(f"# {escape_markdown(h2_title)}\n\n")
        
        for titles, df in data_list:
            h3_title = next((text for level, text in titles if level == 'h3'), None)
            if h3_title:
                f.write(f"## {escape_markdown(h3_title)}\n\n")
            
            # 使用自定义函数将DataFrame转换为Markdown表格
            f.write(df_to_markdown(df))
            f.write("\n\n")
    
    logging.info(f"创建文件: {filepath}")

logging.info(f"所有Markdown文件已创建在 {output_dir} 目录中")

# 计算合并后的总行数
total_merged_rows = sum(len(df) for _, df in all_extracted_data)

logging.info(f"原始表格总行数: {total_original_rows}")
logging.info(f"合并后总行数: {total_merged_rows}")

if total_original_rows == total_merged_rows:
    logging.info("数据完整性检查通过：所有数据都已成功合并")
else:
    logging.warning(f"数据完整性检查失败：原始数据行数 ({total_original_rows}) 与合并后行数 ({total_merged_rows}) 不匹配")

# 输出最终结果
for i, (titles, df) in enumerate(all_extracted_data):
    logging.info(f"表格 {i+1}:")
    for level, text in titles:
        logging.info(f"{level}: {text}")
    print(df)
    print("\n")