import re
from Producer import Producer
class Consumer:
    def __init__(self,raw_text:str,top_n:int=5):
        self.raw_text = raw_text
        self.top_n = top_n
    def clean_and_split(self) -> list[str]:
        if not self.raw_text:
            return []
        text=self.raw_text.lower()
        text=re.sub(r'[^\w\s]','',text)
        words=text.split()
        return words
    def count_words(self,words:list[str]) ->dict[str,int]:
        word_count={}
        for w in words:
            word_count[w]=word_count.get(w,0)+1
        return word_count
    def sort_words(self,words_counts:dict[str,int]) ->list[tuple[str,int]]:
        items = list(words_counts.items())
        sorted_items = sorted(items,key=lambda x:(-x[1],x[0]))
        return sorted_items[:self.top_n]

    def save_results(self, results: list[tuple[str, int]], output_path: str):
        """保存结果到文件"""
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                for index, (word, count) in enumerate(results, 1):
                    f.write(f"{index}. {word}: {count}次\n")
            print(f"✅ 分析完成！结果已保存到 {output_path}")
        except Exception as e:
            print(f"❌ 保存文件失败: {e}")


    def process(self, output_path: str):
        """整合处理流程"""
        words = self.clean_and_split()
        if not words:
            print("⚠️ 没有可处理的文本内容。")
            return

        counts = self.count_words(words)
        top_results = self.sort_words(counts)
        self.save_results(top_results, output_path)

    # ================= 测试运行区 =================


if __name__ == '__main__':
    # 1. 实例化生产者并读取数据
    producer = Producer('E:/yy.txt')
    raw_text = producer.read_file()

    # 2. 实例化消费者并传递数据
    if raw_text:
        consumer = Consumer(raw_text, top_n=100)
        # 3. 启动处理
        consumer.process('E:/output.txt')
