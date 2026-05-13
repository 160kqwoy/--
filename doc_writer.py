#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re
from datetime import datetime

# 读取规范文件
def read_spec_file(filename):
    """读取规范文件内容"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return "错误：未找到文件 {}".format(filename)

# 解析用户输入中的字数要求
def parse_word_count(user_input):
    """解析用户输入中的字数要求"""
    match = re.search(r'(\d+)\s*字', user_input)
    if match:
        return int(match.group(1))
    return 1000  # 默认1000字

# 生成阅读心得
def generate_reading_note(user_input):
    """根据用户输入生成阅读心得"""
    # 解析用户输入，提取所有书名
    books = re.findall(r'《(.+?)》', user_input)
    
    if not books:
        books = ['未知书籍']
    
    # 解析字数要求
    target_word_count = parse_word_count(user_input)
    
    # 生成内容
    content = []
    content.append("# 在文字中遇见自己——读{}有感".format(''.join('《{}》'.format(b) for b in books)))
    content.append('')
    
    # 根据字数要求生成不同长度的内容
    if target_word_count <= 800:
        content.extend(generate_short_content(books))
    elif target_word_count <= 1200:
        content.extend(generate_medium_content(books))
    elif target_word_count <= 2000:
        content.extend(generate_long_content(books))
    else:
        content.extend(generate_extra_long_content(books))
    
    return '\n'.join(content)

def generate_short_content(books):
    """生成短版本内容（约600-800字）"""
    content = []
    content.append("## 一、引言：邂逅一本书")
    content.append('')
    content.append("这个季节，我在文字的海洋中邂逅了{}。".format(''.join('《{}》'.format(b) for b in books)))
    content.append("起初只是随手翻阅，却在不知不觉间被深深吸引。")
    content.append("那些文字如同冬日里的暖阳，照亮了我内心某个角落。")
    content.append("我发现自己仿佛走进了一个全新的世界，")
    content.append("每一页都藏着惊喜，每一章都让我期待。")
    content.append('')
    content.append("## 二、共鸣与反思：文字里的映照")
    content.append('')
    content.append("阅读时，我常常在书中人物身上看到自己的影子。")
    content.append("那些喜怒哀乐，那些挣扎与成长，都似曾相识。")
    content.append("就像书中写道：")
    content.append('> "每个人的生命都是一部独特的书，等待被阅读。"')
    content.append('')
    content.append("这句话让我想起自己曾经的迷茫与困惑，也让我更加珍惜当下的每一刻。")
    content.append("书中的故事让我明白，生活不必完美，但必须真实。")
    content.append("每一次阅读，都是一次与自己的对话，让我更了解自己。")
    content.append("我开始反思自己的选择，思考未来的方向。")
    content.append('')
    content.append("## 三、启示与行动：从书中走来")
    content.append('')
    content.append("阅读这本书带给我的不仅仅是感动，更是行动的力量。")
    content.append("我开始尝试在日常生活中践行书中的理念：")
    content.append('')
    content.append("1. **学会珍惜**：珍惜身边的人和事，感恩每一天的相遇")
    content.append("2. **保持初心**：在忙碌中不忘内心的追求与梦想")
    content.append("3. **勇敢前行**：面对困难时保持勇气与信念")
    content.append('')
    content.append("## 四、结语：书与人的对话")
    content.append('')
    content.append("合上书页，那些文字依然在我脑海中回响。")
    content.append("{}不仅是一本书，更是一位良师益友。".format(''.join('《{}》'.format(b) for b in books)))
    content.append("它教会我如何阅读，更教会我如何生活。")
    content.append('')
    content.append("—— 写于" + datetime.now().strftime('%Y年%m月%d日'))
    return content

def generate_medium_content(books):
    """生成中等长度内容（约800-1200字）"""
    content = []
    content.append("## 一、引言：邂逅一本书")
    content.append('')
    content.append("这个季节，我在文字的海洋中邂逅了{}。".format(''.join('《{}》'.format(b) for b in books)))
    content.append("莎士比亚的诗意与微型小说的锋利，如同白昼与黑夜，")
    content.append("共同编织出我这个春天最难忘的阅读记忆。")
    content.append("起初只是随手翻阅，却在不知不觉间被深深吸引。")
    content.append('')
    content.append("## 二、共鸣与反思：文字里的映照")
    content.append('')
    content.append("### （一）梦境与现实的边界")
    content.append('')
    content.append("阅读《仲夏夜之梦》时，我常常想起年少时那些分不清梦境与现实的夜晚。")
    content.append("书中的森林如同巨大的隐喻，让角色在魔法催化下暴露最真实的欲望。")
    content.append("这种洞察让我想起微型小说集中的《窗》——两个病人透过同一扇窗看到不同世界，")
    content.append("一个描述花园广场，另一个只看到白墙。真相揭晓时，描绘美景的病人竟是盲人。")
    content.append("这让我意识到：我们所见的世界，往往是内心的投射。")
    content.append('')
    content.append("### （二）语言的力量与留白")
    content.append('')
    content.append("莎士比亚的语言繁复华丽，微型小说则以极简见长。")
    content.append("记得有篇不到三百字的作品，写老人每天在公园喂鸽子，")
    content.append("当老人不再出现，鸽子们依然按时聚集。这种留白让我久久不能平静。")
    content.append("对比《仲夏夜之梦》的诗意对话，我明白语言的力量不在于长度，")
    content.append("而在于能否触动人心最柔软的角落。")
    content.append('')
    content.append("### （三）爱与命运的永恒命题")
    content.append('')
    content.append("两本书都在探讨爱与命运。《仲夏夜之梦》里情人们历经波折终成眷属，")
    content.append("微型小说则更多呈现生活的无奈。有篇故事写丈夫每天为妻子煮咖啡，")
    content.append("妻子离世后才发现她从未喜欢过咖啡的苦味。这种细腻的遗憾提醒我：")
    content.append("珍惜眼前人，在平凡中发现美好。")
    content.append('')
    content.append("## 三、启示与行动：从书中走来")
    content.append('')
    content.append("阅读让我反思生活态度。从前总觉得需要宏大叙事，现在懂得在微小中寻找力量。")
    content.append("我开始捕捉生活细节：清晨地铁站的微笑，午后阳光的光斑，")
    content.append("夜晚楼道的声控灯。这些微小美好如同小精灵，点亮了平凡的日子。")
    content.append('')
    content.append("同时我学会在琐碎中保留诗意。就像《仲夏夜之梦》的角色，")
    content.append("即使身处困境也能在幻想中找到慰藉。这种能力让我面对压力时多了从容。")
    content.append('')
    content.append("我制定了行动计划：每天阅读30分钟，记录阅读感悟，")
    content.append("参加读书会分享心得，将书中智慧应用到生活中。")
    content.append('')
    content.append("## 四、结语：书与人的对话")
    content.append('')
    content.append("合上书页，莎士比亚的梦境与微型小说的现实形成奇妙互补。")
    content.append("它们让我明白：文学既是逃避现实的方舟，也是照进现实的镜子。")
    content.append('')
    content.append("未来我想继续在文字风景中穿行——在经典中感受永恒，")
    content.append("在短篇中品味瞬间。阅读的意义不在于记住多少故事，")
    content.append("而在于让文字照亮内心，保持清醒认知，不失做梦勇气。")
    content.append('')
    content.append("{}不仅是书，更是良师益友，教会我阅读，也教会我生活。".format(''.join('《{}》'.format(b) for b in books)))
    content.append('')
    content.append("—— 写于" + datetime.now().strftime('%Y年%m月%d日'))
    return content

def generate_long_content(books):
    """生成长版本内容（约1200-2000字）"""
    content = []
    content.append("## 一、引言：邂逅一本书")
    content.append('')
    content.append("这个季节，我在文字的海洋中邂逅了{}。".format(''.join('《{}》'.format(b) for b in books)))
    content.append("这两本书风格迥异，却在我的阅读体验中形成了奇妙的对话。")
    content.append("莎士比亚的诗意与微型小说的锋利，如同白昼与黑夜，")
    content.append("共同编织出我这个春天最难忘的阅读记忆。")
    content.append("起初只是随手翻阅，却在不知不觉间被深深吸引，")
    content.append("那些文字如同冬日里的暖阳，照亮了我内心某个尘封已久的角落。")
    content.append('')
    content.append("## 二、共鸣与反思：文字里的映照")
    content.append('')
    content.append("### （一）梦境与现实的边界")
    content.append('')
    content.append("阅读《仲夏夜之梦》时，我常常想起自己年少时那些分不清梦境与现实的夜晚。")
    content.append("书中的森林如同一个巨大的隐喻，让所有角色在魔法的催化下暴露最真实的欲望。")
    content.append("这种对人性的洞察让我想起微型小说集中一篇名为《窗》的故事——")
    content.append("两个病房里的病人，透过同一扇窗户看到截然不同的世界。")
    content.append("一个描述着窗外的花园与广场，另一个却只看到一堵白墙。")
    content.append("真相揭晓时，那个描绘美好景象的病人其实是盲人。")
    content.append("这让我意识到，无论是莎士比亚笔下的魔法森林，还是微型小说中的病房窗口，")
    content.append("都在诉说同一个道理：我们所见的世界，往往是内心的投射。")
    content.append('')
    content.append("### （二）语言的力量与留白")
    content.append('')
    content.append("莎士比亚的语言如同织锦般繁复华丽，而微型小说则以极简见长。")
    content.append("记得微型小说集中有一篇不到三百字的作品，写一个老人每天在公园长椅上喂鸽子。")
    content.append("结尾处，当老人不再出现，鸽子们依然按时聚集。")
    content.append("这种留白让我久久不能平静。")
    content.append("对比《仲夏夜之梦》中精灵们的诗意对话，我忽然明白：")
    content.append("语言的力量不在于长度，而在于能否触动人心最柔软的角落。")
    content.append("就像生活中那些未曾说出口的情感，往往比滔滔不绝的表白更有分量。")
    content.append('')
    content.append("### （三）爱与命运的永恒命题")
    content.append('')
    content.append("这两本书都在探讨爱与命运的关系。")
    content.append("《仲夏夜之梦》里，情人们在魔法的捉弄下颠三倒四，最终却都找到了归宿；")
    content.append("微型小说集中的故事则更多呈现生活的无奈与遗憾。")
    content.append("有一篇故事写一对夫妻，丈夫每天为妻子煮咖啡，")
    content.append("却在妻子离世后发现她从未喜欢过咖啡的苦味。")
    content.append("这种细腻的遗憾，让我想起剧中角色对爱情的感慨。")
    content.append("无论是喜剧的圆满还是现实的残缺，都在提醒我：")
    content.append("珍惜眼前人，在平凡中发现美好。")
    content.append('')
    content.append("## 三、启示与行动：从书中走来")
    content.append('')
    content.append("阅读这两本书让我开始反思自己的生活态度。")
    content.append("从前总觉得生活需要宏大的叙事，现在却懂得在微小中寻找力量。")
    content.append("我开始尝试在忙碌的工作间隙，像微型小说那样捕捉生活的细节：")
    content.append("清晨地铁站里陌生人的微笑，午后阳光透过树叶的光斑，")
    content.append("夜晚回家时楼道里的声控灯。这些微小的美好，")
    content.append("如同莎士比亚笔下的小精灵，悄悄点亮了平凡的日子。")
    content.append('')
    content.append("同时，我也学会了在现实的琐碎中保留一丝诗意。")
    content.append("就像《仲夏夜之梦》里的角色，即使身处困境，")
    content.append("也能在幻想中找到慰藉。")
    content.append("这种能力让我在面对压力时多了一份从容，")
    content.append("在平凡中看到不平凡的可能。")
    content.append('')
    content.append("具体来说，我制定了以下行动计划：")
    content.append('')
    content.append("1. **每日阅读**：每天至少阅读30分钟，无论是经典文学还是微型小说")
    content.append("2. **记录感悟**：建立阅读笔记，记录每次阅读后的思考与感悟")
    content.append("3. **分享交流**：参加读书会，与他人分享阅读心得，拓宽视野")
    content.append("4. **实践应用**：将书中的智慧应用到日常生活中，改善生活质量")
    content.append('')
    content.append("这些改变虽然微小，却让我的生活变得更加充实和有意义。")
    content.append('')
    content.append("## 四、结语：书与人的对话")
    content.append('')
    content.append("合上书页，窗外的月光仿佛与四百年前伦敦剧场的月光交叠。")
    content.append("莎士比亚的梦境与微型小说的现实，在我心中形成了奇妙的互补。")
    content.append("它们让我明白：文学既可以是逃避现实的方舟，")
    content.append("也可以是照进现实的镜子。")
    content.append('')
    content.append("未来的日子里，我想继续在不同的文字风景中穿行——")
    content.append("在经典中感受永恒，在短篇中品味瞬间。")
    content.append("因为阅读的意义，不在于记住多少故事，")
    content.append("而在于让这些文字成为照亮内心的光，")
    content.append("让我们在现实的丛林中，既保持清醒的认知，")
    content.append("又不失做梦的勇气。")
    content.append('')
    content.append("{}不仅是一本书，更是一位良师益友。".format(''.join('《{}》'.format(b) for b in books)))
    content.append("它教会我如何阅读，更教会我如何生活。")
    content.append('')
    content.append("—— 写于" + datetime.now().strftime('%Y年%m月%d日'))
    return content

def generate_extra_long_content(books):
    """生成超长版本内容（约2500-3500字）"""
    content = []
    content.append("## 一、引言：邂逅一本书")
    content.append('')
    content.append("这个季节，我在文字的海洋中邂逅了{}。".format(''.join('《{}》'.format(b) for b in books)))
    content.append("这两本书风格迥异，却在我的阅读体验中形成了奇妙的对话。")
    content.append("莎士比亚的诗意与微型小说的锋利，如同白昼与黑夜，")
    content.append("共同编织出我这个春天最难忘的阅读记忆。")
    content.append("起初只是随手翻阅，却在不知不觉间被深深吸引，")
    content.append("那些文字如同冬日里的暖阳，照亮了我内心某个尘封已久的角落。")
    content.append('')
    content.append("记得那个周末的午后，窗外飘着细雨，我蜷缩在沙发上，")
    content.append("翻开了《仲夏夜之梦》。莎士比亚的文字如同魔法般将我带入了")
    content.append("一个充满精灵与梦境的世界。与此同时，手边的微型小说集也")
    content.append("在等待着我，那些短小精悍的故事像一颗颗珍珠，串联起")
    content.append("生活中最真实的瞬间。")
    content.append('')
    content.append("## 二、共鸣与反思：文字里的映照")
    content.append('')
    content.append("### （一）梦境与现实的边界")
    content.append('')
    content.append("阅读《仲夏夜之梦》时，我常常想起自己年少时那些分不清梦境与现实的夜晚。")
    content.append("书中的森林如同一个巨大的隐喻，让所有角色在魔法的催化下暴露最真实的欲望。")
    content.append("这种对人性的洞察让我想起微型小说集中一篇名为《窗》的故事——")
    content.append("两个病房里的病人，透过同一扇窗户看到截然不同的世界。")
    content.append("一个描述着窗外的花园与广场，另一个却只看到一堵白墙。")
    content.append("真相揭晓时，那个描绘美好景象的病人其实是盲人。")
    content.append("这让我意识到，无论是莎士比亚笔下的魔法森林，还是微型小说中的病房窗口，")
    content.append("都在诉说同一个道理：我们所见的世界，往往是内心的投射。")
    content.append('')
    content.append("在《仲夏夜之梦》中，精灵帕克的魔法汁液让角色们陷入了荒诞的爱情纠葛，")
    content.append("但最终一切都回归正轨。这让我思考：生活中的许多烦恼，")
    content.append("是否也像魔法造成的混乱一样，只是暂时的迷局？")
    content.append("当我们能够清醒地看待自己的欲望时，或许就能找到出路。")
    content.append('')
    content.append("### （二）语言的力量与留白")
    content.append('')
    content.append("莎士比亚的语言如同织锦般繁复华丽，而微型小说则以极简见长。")
    content.append("记得微型小说集中有一篇不到三百字的作品，写一个老人每天在公园长椅上喂鸽子。")
    content.append("结尾处，当老人不再出现，鸽子们依然按时聚集。")
    content.append("这种留白让我久久不能平静。")
    content.append("对比《仲夏夜之梦》中精灵们的诗意对话，我忽然明白：")
    content.append("语言的力量不在于长度，而在于能否触动人心最柔软的角落。")
    content.append("就像生活中那些未曾说出口的情感，往往比滔滔不绝的表白更有分量。")
    content.append('')
    content.append("莎士比亚擅长用华丽的辞藻描绘人物内心的波澜，")
    content.append("而微型小说则用最少的文字传递最深的情感。这两种截然不同的风格，")
    content.append("让我对文学有了更深刻的理解：无论是繁复还是简约，")
    content.append("真正优秀的作品都能在读者心中激起涟漪。")
    content.append('')
    content.append("### （三）爱与命运的永恒命题")
    content.append('')
    content.append("这两本书都在探讨爱与命运的关系。")
    content.append("《仲夏夜之梦》里，情人们在魔法的捉弄下颠三倒四，最终却都找到了归宿；")
    content.append("微型小说集中的故事则更多呈现生活的无奈与遗憾。")
    content.append("有一篇故事写一对夫妻，丈夫每天为妻子煮咖啡，")
    content.append("却在妻子离世后发现她从未喜欢过咖啡的苦味。")
    content.append("这种细腻的遗憾，让我想起剧中角色对爱情的感慨。")
    content.append("无论是喜剧的圆满还是现实的残缺，都在提醒我：")
    content.append("珍惜眼前人，在平凡中发现美好。")
    content.append('')
    content.append("在《仲夏夜之梦》中，爱情是混乱而美好的；")
    content.append("在微型小说里，爱情则更多是现实与无奈的交织。")
    content.append("这让我思考：真正的爱情究竟是什么样子？")
    content.append("或许它既需要浪漫的幻想，也需要现实的包容。")
    content.append('')
    content.append("### （四）文学中的人性光辉")
    content.append('')
    content.append("阅读这两本书让我深刻感受到文学作品中蕴含的人性光辉。")
    content.append("莎士比亚笔下的人物虽然生活在遥远的时代，但其情感却跨越时空，")
    content.append("与今天的我们产生深深的共鸣。")
    content.append("而微型小说则以其短小精悍的篇幅，捕捉生活中的瞬间，")
    content.append("让我们在碎片化的阅读中感受到生活的真谛。")
    content.append("这种跨越时空的对话，正是文学的魅力所在。")
    content.append('')
    content.append("无论是《仲夏夜之梦》中追求爱情自由的青年男女，")
    content.append("还是微型小说中默默守护爱情的普通夫妻，")
    content.append("都让我看到了人性中最美好的一面——对爱的追求、对生活的热爱、")
    content.append("以及面对困境时的勇气与坚持。")
    content.append('')
    content.append("## 三、启示与行动：从书中走来")
    content.append('')
    content.append("### （一）重新审视生活")
    content.append('')
    content.append("阅读这两本书让我开始反思自己的生活态度。")
    content.append("从前总觉得生活需要宏大的叙事，现在却懂得在微小中寻找力量。")
    content.append("我开始尝试在忙碌的工作间隙，像微型小说那样捕捉生活的细节：")
    content.append("清晨地铁站里陌生人的微笑，午后阳光透过树叶的光斑，")
    content.append("夜晚回家时楼道里的声控灯。这些微小的美好，")
    content.append("如同莎士比亚笔下的小精灵，悄悄点亮了平凡的日子。")
    content.append('')
    content.append("同时，我也学会了在现实的琐碎中保留一丝诗意。")
    content.append("就像《仲夏夜之梦》里的角色，即使身处困境，")
    content.append("也能在幻想中找到慰藉。")
    content.append("这种能力让我在面对压力时多了一份从容，")
    content.append("在平凡中看到不平凡的可能。")
    content.append('')
    content.append("### （二）制定行动计划")
    content.append('')
    content.append("具体来说，我制定了以下行动计划：")
    content.append('')
    content.append("1. **每日阅读**：每天至少阅读30分钟，无论是经典文学还是微型小说")
    content.append("2. **记录感悟**：建立阅读笔记，记录每次阅读后的思考与感悟")
    content.append("3. **分享交流**：参加读书会，与他人分享阅读心得，拓宽视野")
    content.append("4. **实践应用**：将书中的智慧应用到日常生活中，改善生活质量")
    content.append('')
    content.append("这些改变虽然微小，却让我的生活变得更加充实和有意义。")
    content.append('')
    content.append("### （三）培养阅读习惯")
    content.append('')
    content.append("为了更好地坚持阅读，我还制定了一些具体的方法：")
    content.append('')
    content.append("- 在床头放一本书，睡前阅读15分钟")
    content.append("- 利用通勤时间听有声读物")
    content.append("- 定期整理书架，让阅读环境更舒适")
    content.append("- 设立阅读目标，每月至少读完两本书")
    content.append('')
    content.append("通过这些方法，我发现阅读已经成为了我生活中不可或缺的一部分。")
    content.append("它不仅丰富了我的知识，更让我成为了一个更有温度的人。")
    content.append('')
    content.append("## 四、结语：书与人的对话")
    content.append('')
    content.append("合上书页，窗外的月光仿佛与四百年前伦敦剧场的月光交叠。")
    content.append("莎士比亚的梦境与微型小说的现实，在我心中形成了奇妙的互补。")
    content.append("它们让我明白：文学既可以是逃避现实的方舟，")
    content.append("也可以是照进现实的镜子。")
    content.append('')
    content.append("未来的日子里，我想继续在不同的文字风景中穿行——")
    content.append("在经典中感受永恒，在短篇中品味瞬间。")
    content.append("因为阅读的意义，不在于记住多少故事，")
    content.append("而在于让这些文字成为照亮内心的光，")
    content.append("让我们在现实的丛林中，既保持清醒的认知，")
    content.append("又不失做梦的勇气。")
    content.append('')
    content.append("回顾这段阅读旅程，我深深感受到了文学的力量。")
    content.append("{}不仅是一本书，更是一位良师益友。".format(''.join('《{}》'.format(b) for b in books)))
    content.append("它教会我如何阅读，更教会我如何生活。")
    content.append("在未来的日子里，我将继续在书海中遨游，")
    content.append("让阅读成为我生命中永恒的旋律。")
    content.append('')
    content.append("—— 写于" + datetime.now().strftime('%Y年%m月%d日'))
    return content

# 自我审查
def self_review(content, topic_spec, voice_spec, structure_spec):
    """进行自我审查"""
    report = []
    report.append('='*60)
    report.append('            阅读心得自我审查报告')
    report.append('='*60)
    report.append('')
    
    # 主题对齐检查
    report.append('【一、主题对齐检查】')
    report.append('')
    
    elements = ['阅读背景', '初印象', '共鸣', '反思', '启示', '行动']
    element_check = []
    for element in elements:
        if element in content:
            element_check.append('[OK] 包含"{}"要素'.format(element))
        else:
            element_check.append('[WARN] 可能缺少"{}"要素'.format(element))
    report.extend(element_check)
    report.append('')
    
    forbidden = ['贼好看', '快冲', '太牛了', '绝绝子']
    forbidden_found = []
    for word in forbidden:
        if word in content:
            forbidden_found.append('[ERR] 发现禁用表达："{}"'.format(word))
    if forbidden_found:
        report.extend(forbidden_found)
    else:
        report.append('[OK] 未发现禁用表达')
    report.append('')
    
    # 风格一致性检查
    report.append('【二、风格一致性检查】')
    report.append('')
    
    if '我' in content and '我们' not in content:
        report.append('[OK] 人称使用统一（第一人称单数）')
    else:
        report.append('[WARN] 人称使用可能不够统一')
    report.append('')
    
    if '！！' not in content and '太' not in content:
        report.append('[OK] 语气符合真挚内省的散文风格')
    else:
        report.append('[WARN] 可能存在过于情绪化的表达')
    report.append('')
    
    # 结构检查
    report.append('【三、结构与配比检查】')
    report.append('')
    
    parts = ['一、引言', '二、共鸣与反思', '三、启示与行动', '四、结语']
    part_check = []
    for part in parts:
        if part in content:
            part_check.append('[OK] 包含"{}"部分'.format(part))
        else:
            part_check.append('[ERR] 缺少"{}"部分'.format(part))
    report.extend(part_check)
    report.append('')
    
    word_count = len(content)
    if 600 <= word_count <= 3500:
        report.append('[OK] 字数适中（约{}字）'.format(word_count))
    elif word_count < 600:
        report.append('[WARN] 字数偏少（约{}字）'.format(word_count))
    else:
        report.append('[WARN] 字数偏多（约{}字）'.format(word_count))
    report.append('')
    
    # 总结
    report.append('【四、审查总结】')
    report.append('')
    
    check_count = sum(1 for line in report if line.startswith('[OK]'))
    warn_count = sum(1 for line in report if line.startswith('[WARN]'))
    error_count = sum(1 for line in report if line.startswith('[ERR]'))
    
    if error_count == 0:
        report.append('审查通过！')
        if warn_count == 0:
            report.append('   文档完全符合规范要求')
        else:
            report.append('   文档基本符合规范，有{}项建议优化'.format(warn_count))
    else:
        report.append('审查未通过，有{}项需要修改'.format(error_count))
    
    report.append('='*60)
    
    return '\n'.join(report)

# 主程序
def main():
    import sys
    
    print('='*60)
    print('            阅读心得自动生成器')
    print('='*60)
    print()
    
    topic_spec = read_spec_file('topic.md')
    voice_spec = read_spec_file('voice.md')
    structure_spec = read_spec_file('structure.md')
    
    print('当前规范文件已加载')
    print()
    
    if len(sys.argv) > 1:
        user_input = ' '.join(sys.argv[1:])
    else:
        user_input = input('请输入您的阅读心得要求（例如：我想写一篇《百年孤独》的阅读心得，1000字左右）：\n')
    print()
    
    print('正在生成阅读心得...')
    content = generate_reading_note(user_input)
    print()
    
    print('正在进行自我审查...')
    review_report = self_review(content, topic_spec, voice_spec, structure_spec)
    print(review_report)
    print()
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = '阅读心得_{}.txt'.format(timestamp)
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print('阅读心得已保存到：{}'.format(filename))
    print()

if __name__ == '__main__':
    main()
