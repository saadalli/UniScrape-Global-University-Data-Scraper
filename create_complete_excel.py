import pandas as pd

# Create comprehensive data structure for all professors
professors_data = [
    # ===== PEKING UNIVERSITY - NATIONAL SCHOOL OF DEVELOPMENT =====
    {
        "University Name": "Peking University",
        "Professor Name": "DENG Ziliang",
        "Position": "Full Professor with Tenure, Ministry of Education Chang Jiang Young Scholar",
        "Email": "zldeng@nsd.pku.edu.cn",
        "Keywords": "Corporate Global Strategy",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "FU Jun",
        "Position": "Professor of Political Economy and Public Policy",
        "Email": "fujun@pku.edu.cn",
        "Keywords": "Comparative Public Policy, International Political Economy",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "GONG Yuzhen",
        "Position": "Professor of Management, Deputy Dean of BiMBA",
        "Email": "jamesgong@nsd.pku.edu.cn",
        "Keywords": "Sun Tzu's Art of War, Leadership and Competitive Strategy",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "HAI Wen",
        "Position": "Professor of Economics",
        "Email": "wenhai@pku.edu.cn",
        "Keywords": "International Economics (Trade), Development Economics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "HOU Hong",
        "Position": "Assistant Professor in Management",
        "Email": "hh@nsd.pku.edu.cn",
        "Keywords": "Corporate Strategy, Business Ecosystem, Business Model",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "HU Jiayin",
        "Position": "Assistant Professor of Finance",
        "Email": "jyhu@nsd.pku.edu.cn",
        "Keywords": "Fintech, Banking, Corporate Finance",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "HU Ju",
        "Position": "Tenured Associate Professor of Economics",
        "Email": "juhu@nsd.pku.edu.cn",
        "Keywords": "Finance, Corporate Finance, Asset Valuation",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "HUANG Qingyang",
        "Position": "Assistant Professor",
        "Email": "qyhuang@nsd.pku.edu.cn",
        "Keywords": "Development Economics, Environmental Economics, Political Economy",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "HUANG Wei",
        "Position": "Peking University Boya Young Fellow, Associate Professor with Tenure",
        "Email": "huangwei@pku.edu.cn",
        "Keywords": "Public Economics, Labor Economics, Health Economics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "HUANG Yiping",
        "Position": "Peking University Boya Distinguished Professor, Dean of NSD",
        "Email": "yhuang@nsd.pku.edu.cn",
        "Keywords": "Macroeconomic Policy, Financial Reforms",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "HUANG Zhuo",
        "Position": "Professor of Economics, Deputy Dean of NSD",
        "Email": "zhuohuang@nsd.pku.edu.cn",
        "Keywords": "Financial Econometrics, Derivatives Pricing, Fintech",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "LEI Xiaoyan",
        "Position": "Peking University Boya Chair Professor, Chair of Management Council",
        "Email": "xylei@nsd.pku.edu.cn",
        "Keywords": "Labor Economics, Health Economics, Applied Econometrics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "LI Ling",
        "Position": "Mulan Chair Professor of Economics",
        "Email": "lingli@nsd.pku.edu.cn",
        "Keywords": "Health Economics, Health Service Management, Economic Growth",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "LI Lintong",
        "Position": "Assistant Professor",
        "Email": "lintongl@nsd.pku.edu.cn",
        "Keywords": "Macroeconomics, Labor Economics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "LI Lixing",
        "Position": "Professor of Economics, Peking University Boya Young Fellow",
        "Email": "lilixing@nsd.pku.edu.cn",
        "Keywords": "Public Economics, Development Economics, Digital Economy",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "LI Minghao",
        "Position": "Assistant Professor of Economics",
        "Email": "mhli@nsd.pku.edu.cn",
        "Keywords": "Macroeconomics, Monetary Economics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "Justin Yifu LIN",
        "Position": "Peking University Boya Chair Professor, Honorary Dean of NSD",
        "Email": "justinlin@nsd.pku.edu.cn",
        "Keywords": "Agricultural Economics, Development Economics, Economic Reforms",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "LIU Shiyao",
        "Position": "Assistant Professor",
        "Email": "shiyaoliu@nsd.pku.edu.cn",
        "Keywords": "Political Methodology, Chinese Politics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "LONG Xianling",
        "Position": "Assistant Professor, Peking University Boya Young Fellow",
        "Email": "xianlinglong@nsd.pku.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "MA Hao",
        "Position": "Fashu Chair Professor of Management",
        "Email": "hma@nsd.pku.edu.cn",
        "Keywords": "Strategic Management, Business Model Innovation",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "MA Jingjing",
        "Position": "Associate Professor with Tenure, Vice Dean of BiMBA",
        "Email": "jingjingma@nsd.pku.edu.cn",
        "Keywords": "Judgment and Decision Making, Socially Responsible Behavior",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "MIN Weifang",
        "Position": "Professor of Economics of Education",
        "Email": "wfmin@pku.edu.cn",
        "Keywords": "Economics of Education, Educational Policy Analysis",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "PENG Cong",
        "Position": "Assistant Professor",
        "Email": "congpeng@nsd.pku.edu.cn",
        "Keywords": "Urban and Development Economics, Environmental Economics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "SHEN Yan",
        "Position": "Professor of Economics, Ant Group Professor",
        "Email": "yshen@nsd.pku.edu.cn",
        "Keywords": "Textual analysis, Fintech, Micro-finance",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "WANG Hao",
        "Position": "Professor of Economics, Sinar Mas Professor",
        "Email": "hwang@nsd.pku.edu.cn",
        "Keywords": "Industrial organization, Antitrust, Microeconomic theory",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "WANG Lan",
        "Position": "Assistant Professor",
        "Email": "lanwang@nsd.pku.edu.cn",
        "Keywords": "Human Resource Management, People Analytics, Leadership",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "WANG Min",
        "Position": "Associate Professor of Economics",
        "Email": "wangmin@nsd.pku.edu.cn",
        "Keywords": "Environmental and Resource Economics, Energy Economics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "WANG Yuan",
        "Position": "Assistant Professor",
        "Email": "yuanwang@nsd.pku.edu.cn",
        "Keywords": "Global China, African Politics, Comparative Political Economy",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "XI Tianyang",
        "Position": "Assistant Professor of Political Science",
        "Email": "tyxi@nsd.pku.edu.cn",
        "Keywords": "Political Economy, Comparative Politics, Institutional Economics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "XING Jianwei",
        "Position": "Associate Professor with Tenure",
        "Email": "jerryxing@nsd.pku.edu.cn",
        "Keywords": "Environmental and Energy Economics, Applied Microeconomics, Empirical Industrial Organization",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "XING Yiqing",
        "Position": "Peking University Boya Young Fellow, Associate Professor",
        "Email": "xingyq@nsd.pku.edu.cn",
        "Keywords": "Social and Economic Networks, Microeconomics Theory",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "XU Huayu",
        "Position": "Assistant Professor of Economics",
        "Email": "hyxu@nsd.pku.edu.cn",
        "Keywords": "Development Economics, Political Economy",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "XU Jianguo",
        "Position": "Associate Professor with Tenure, Sinar Mas Scholar",
        "Email": "jgxu@nsd.pku.edu.cn",
        "Keywords": "Macroeconomics, Finance, International Economics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "XU Jintao",
        "Position": "Peking University Boya Distinguished Professor, Director China Center for Energy and Development",
        "Email": "xujt@pku.edu.cn",
        "Keywords": "Environmental and Energy Economics, Forest management, Carbon economics, Co-editor Environment and Development Economics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "XUE Sifan",
        "Position": "Assistant Professor",
        "Email": "sifanx@nsd.pku.edu.cn",
        "Keywords": "International Trade, Macroeconomics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "YI Junjian",
        "Position": "Peking University Boya Distinguished Professor",
        "Email": "junjian@nsd.pku.edu.cn",
        "Keywords": "Health Economics, Labor Demographics, Human Capital",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "YU Changhua",
        "Position": "Professor of Economics, Ministry of Education Chang Jiang Young Scholar",
        "Email": "changhuayu@nsd.pku.edu.cn",
        "Keywords": "International Finance, Monetary Economics, Financial Macroeconomics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "YU Hang",
        "Position": "Assistant Professor of Economics",
        "Email": "hyu@nsd.pku.edu.cn",
        "Keywords": "Development Economics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "ZHANG Dandan",
        "Position": "Full Professor of Economics, Deputy Dean of NSD",
        "Email": "ddzhang@nsd.pku.edu.cn",
        "Keywords": "Labor Economics, Applied Econometrics, Experimental Economics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "ZHANG Li",
        "Position": "Fa-Shu Chair Professor of Management",
        "Email": "leezhang@nsd.pku.edu.cn",
        "Keywords": "Consumer Behavior, Brand Extension",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "ZHANG Junni",
        "Position": "Associate Professor of Statistics",
        "Email": "zjn@nsd.pku.edu.cn",
        "Keywords": "Bayesian Demography, Causal Inference, Data Mining",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "ZHANG Weiying",
        "Position": "Peking University Boya Distinguished Professor",
        "Email": "wyzhang@nsd.pku.edu.cn",
        "Keywords": "Industrial organization, Game theory and society",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "ZHAO Bo",
        "Position": "Tenured Associate Professor of Economics",
        "Email": "zhaobo@nsd.pku.edu.cn",
        "Keywords": "Macroeconomics, Labor Economics, Chinese Economy",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "ZHOU Qiren",
        "Position": "Peking University Boya Chair Professor, Professor of Economics",
        "Email": "qrzhou@nsd.pku.edu.cn",
        "Keywords": "New institutional economics, Development economics",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },
    {
        "University Name": "Peking University",
        "Professor Name": "ZHOU Yongmei",
        "Position": "Professor of Practice in Institutional Development of ISSCAD",
        "Email": "ymzhou@nsd.pku.edu.cn",
        "Keywords": "Institutional Development",
        "Data Link": "https://en.nsd.pku.edu.cn/faculty/fulltime/index.htm"
    },

    # ===== FUDAN UNIVERSITY =====
    {
        "University Name": "Fudan University",
        "Professor Name": "CAI Xiaoyue",
        "Position": "Assistant Professor",
        "Email": "caixiaoyue@fudan.edu.cn",
        "Keywords": "World Economy, International Economics, International Trade",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "CHANG Zhongyang",
        "Position": "Faculty Member",
        "Email": "changzy@fudan.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "CHEN Dazhong",
        "Position": "Professor, Deputy Director of World Economy Department",
        "Email": "chengdz@fudan.edu.cn",
        "Keywords": "International Economics, Service Economy",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/C.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "CHEN Dengke",
        "Position": "Faculty Member",
        "Email": "Not available",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/C.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "CHEN Dongmei",
        "Position": "Faculty Member",
        "Email": "dmchen@fudan.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/C.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "CHEN Shiyi",
        "Position": "Professor, Changjiang Scholar, Director of Center for Sustainable Development Studies",
        "Email": "shiyichen@fudan.edu.cn",
        "Keywords": "Energy environment and development economics, Applied econometrics, Risk management, Economic transformation and finance development, Green finance",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/C.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "CHEN Shuo",
        "Position": "Faculty Member",
        "Email": "cs@fudan.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/C.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "CHEN Zhao",
        "Position": "Faculty Member",
        "Email": "zhaocheng@fudan.edu.cn",
        "Keywords": "Chinese Economy, Urban and Regional Economics, Industrial Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/C.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "DING Chun",
        "Position": "Faculty Member",
        "Email": "chunding@fudan.edu.cn",
        "Keywords": "European integration, Globalization, Belt and Road Initiative",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "DUAN Baige",
        "Position": "Faculty Member",
        "Email": "duanbaige@fudan.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "HANG Xing",
        "Position": "Faculty Member",
        "Email": "hangxing@fudan.edu.cn",
        "Keywords": "Investment, Public finance",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/H.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "HE Xiyou",
        "Position": "Faculty Member",
        "Email": "hexy@fudan.edu.cn",
        "Keywords": "Foreign Direct Investment, Transnational Management, Industrial Catch up, E-business, Asian Economy",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/H.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "HE Guanghui",
        "Position": "Faculty Member",
        "Email": "he_bright@sina.com",
        "Keywords": "Money and Banking, Corporate Finance",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/H.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "LAN Xiaohuan",
        "Position": "Faculty Member",
        "Email": "xhlan@fudan.edu.cn",
        "Keywords": "Economic development and political economy of China",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/L/1.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "LIU Qingfu",
        "Position": "Faculty Member",
        "Email": "liuqf@fudan.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/L/1.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "LIU Yu",
        "Position": "Faculty Member",
        "Email": "yu_liu@fudan.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/L/1.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "LU Hanyin",
        "Position": "Faculty Member",
        "Email": "luhanyin@fudan.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/L/1.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "LU Hua",
        "Position": "Faculty Member",
        "Email": "luhua@fudan.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/L/1.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "LU Qianjing",
        "Position": "Professor",
        "Email": "qjlu@fudan.edu.cn",
        "Keywords": "International Finance, Monetary Theory and Policy",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/L/1.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "LUO Changyuan",
        "Position": "Faculty Member",
        "Email": "chyluo@fudan.edu.cn",
        "Keywords": "Global effect of China's economic growth, Export expansion, Financial development, Industrial upgrading",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/L/1.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "LUO Zhongzhou",
        "Position": "Faculty Member",
        "Email": "luozhongzhou@fudan.edu.cn",
        "Keywords": "International finance, Capital markets",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/L/1.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "WU Jianfeng",
        "Position": "Faculty Member",
        "Email": "wujianfeng@fudan.edu.cn",
        "Keywords": "Urban and Regional Economics, Real Estate Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/W/1.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "WU Libo",
        "Position": "Professor, Executive Deputy Director of Center for Energy Economy and Strategic Studies",
        "Email": "wulibo@fudan.edu.cn",
        "Keywords": "Environmental and climate change economics, Energy and power market economics, Energy policy, Climate change international negotiation",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/W/1.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "WANG Yongqian",
        "Position": "Faculty Member",
        "Email": "yongqiwang@fudan.edu.cn",
        "Keywords": "Chinese Economy, Development Economics, Microeconomic Theory",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/W/1.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "XU Xiaofeng",
        "Position": "Faculty Member",
        "Email": "xfxu@fudan.edu.cn",
        "Keywords": "Finance, Audit, Tax Revenue",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/3.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "XU Ye",
        "Position": "Faculty Member",
        "Email": "xuye@fudan.edu.cn",
        "Keywords": "Accounting, Finance, Taxation",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/3.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "XU Youchuan",
        "Position": "Faculty Member",
        "Email": "ycxu@fudan.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/3.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "YANG Changjiang",
        "Position": "Faculty Member",
        "Email": "chjyang@fudan.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/3.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "YANG Qing",
        "Position": "Faculty Member",
        "Email": "qyang@fudan.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/3.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "YAN Lixin",
        "Position": "Faculty Member",
        "Email": "lxyan@ccamls.org",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/3.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "YAO Jing",
        "Position": "Faculty Member",
        "Email": "yaojing@fudan.edu.cn",
        "Keywords": "Behavioral Finance, Financial Risk Management, Cultural Differences",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/3.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "YIN Chen",
        "Position": "Faculty Member",
        "Email": "challengey@sina.com",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/3.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "YU Xiancai",
        "Position": "Faculty Member",
        "Email": "yxc@fudan.edu.cn",
        "Keywords": "Public finance, Taxation, Public economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/2.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "YUAN Tangjun",
        "Position": "Faculty Member",
        "Email": "yuan@fudan.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/3.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "YUAN Zhigang",
        "Position": "Faculty Member",
        "Email": "zgyuan@fudan.edu.cn",
        "Keywords": "Macroeconomy",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/3.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "ZHANG Huiming",
        "Position": "Faculty Member",
        "Email": "hmzhangfd@sohu.com",
        "Keywords": "Socialist Economic Theory, Enterprise Theory and Practice, Industrial Economy and Regional Economy",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/2.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "ZHANG Jinqing",
        "Position": "Professor, Vice Dean of School of Economics",
        "Email": "zhangjq@fudan.edu.cn",
        "Keywords": "Mathematical Finance, Financial Risk Management, Financial Engineering, Financial Opening, Financial Safety",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/2.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "ZHANG Jun",
        "Position": "Dean of School of Economics, Director of China Center for Economic Studies",
        "Email": "junzhang_2000@fudan.edu.cn",
        "Keywords": "Contemporary Chinese economy",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/2.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "ZHANG Luyang",
        "Position": "Faculty Member",
        "Email": "zhangly@fudan.edu.cn",
        "Keywords": "Venture Capital and Technological Innovation",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/2.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "ZHANG Qi",
        "Position": "Faculty Member",
        "Email": "zhangqifd@fudan.edu.cn",
        "Keywords": "Comparative Political Economy, Development Economy, Chinese Politics and Economy",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/2.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "ZHANG Shiying",
        "Position": "Faculty Member",
        "Email": "zhangshiying@fudan.edu.cn",
        "Keywords": "Interest theory, Insurance finance",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/2.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "ZHANG Tao",
        "Position": "Faculty Member",
        "Email": "zhangtao@fudan.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/2.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "ZHANG Weiping",
        "Position": "Faculty Member",
        "Email": "zhangwp@fudan.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/2.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "ZHANG Xule",
        "Position": "Faculty Member",
        "Email": "zhxule@fudan.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/2.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "ZHANG Yan",
        "Position": "Faculty Member",
        "Email": "yanzhang_fd@fudan.edu.cn",
        "Keywords": "Fiscal Decentralization, Economic Growth, Chinese Economy",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/Z.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "ZHANG Yuan",
        "Position": "Faculty Member",
        "Email": "zhangyuanfd@fudan.edu.cn",
        "Keywords": "Micro Finance, Poverty in Rural China, Social Network, Labor Migration",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/All/1.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "ZHANG Zongxin",
        "Position": "Faculty Member",
        "Email": "zhangzongxin@fudan.edu.cn",
        "Keywords": "Security Market",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/Z.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "ZHENG Hui",
        "Position": "Faculty Member",
        "Email": "zhenghui@fudan.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/Z.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "ZHOU Guangyou",
        "Position": "Faculty Member",
        "Email": "zgy@fudan.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/Z.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "ZHOU Yi",
        "Position": "Faculty Member",
        "Email": "zhou-yi@fudan.edu.cn",
        "Keywords": "Finance, Asset Valuation, International Business",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/Z.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "ZHU Hongfei",
        "Position": "Faculty Member",
        "Email": "zhuhongfei@fudan.edu.cn",
        "Keywords": "Economics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/Z.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "ZHU Hongxin",
        "Position": "Faculty Member",
        "Email": "zhuhongxin@fudan.edu.cn",
        "Keywords": "Economical Mathematics",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/Z.htm"
    },
    {
        "University Name": "Fudan University",
        "Professor Name": "ZHU Ye",
        "Position": "Faculty Member",
        "Email": "zhuye@fudan.edu.c",
        "Keywords": "Corporate Finance",
        "Data Link": "https://econ.fudan.edu.cn/en/Faculty/Z.htm"
    },

    # ===== RENMIN UNIVERSITY =====
    {
        "University Name": "Renmin University of China",
        "Professor Name": "WEI Chu",
        "Position": "Professor, Doctoral Tutor, Distinguished Scholar - Department of Energy Economics",
        "Email": "chenzhanming@ruc.edu.cn",
        "Keywords": "Energy Economics, Environmental Economics, Applied Econometrics",
        "Data Link": "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"
    },
    {
        "University Name": "Renmin University of China",
        "Professor Name": "CHEN Zhanming",
        "Position": "Professor, Doctoral Tutor, Distinguished Scholar - Department of Energy Economics",
        "Email": "chenzhanming@ruc.edu.cn",
        "Keywords": "Energy Economics",
        "Data Link": "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"
    },
    {
        "University Name": "Renmin University of China",
        "Professor Name": "SONG Feng",
        "Position": "Professor, Doctoral Tutor, Distinguished Scholar - Department of Energy Economics",
        "Email": "songfeng@ruc.edu.cn",
        "Keywords": "Energy Economics",
        "Data Link": "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"
    },
    {
        "University Name": "Renmin University of China",
        "Professor Name": "ZHOU Wenji",
        "Position": "Professor, Distinguished Scholar - Department of Energy Economics",
        "Email": "zhouwenji@ruc.edu.cn",
        "Keywords": "Energy Economics",
        "Data Link": "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"
    },
    {
        "University Name": "Renmin University of China",
        "Professor Name": "HUANG Ying",
        "Position": "Associate Professor - Department of Energy Economics",
        "Email": "Not available",
        "Keywords": "Energy Economics",
        "Data Link": "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"
    },
    {
        "University Name": "Renmin University of China",
        "Professor Name": "CHEN Hao",
        "Position": "Associate Professor, Distinguished Scholar - Department of Energy Economics",
        "Email": "Not available",
        "Keywords": "Energy Economics",
        "Data Link": "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"
    },
    {
        "University Name": "Renmin University of China",
        "Professor Name": "GUO Bowei",
        "Position": "Associate Professor, Distinguished Scholar - Department of Energy Economics",
        "Email": "b.guo@ruc.edu.cn",
        "Keywords": "Energy Economics",
        "Data Link": "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"
    },
    {
        "University Name": "Renmin University of China",
        "Professor Name": "LIU Yang",
        "Position": "Associate Professor, Distinguished Scholar - Department of Energy Economics",
        "Email": "Not available",
        "Keywords": "Energy Economics",
        "Data Link": "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"
    },
    {
        "University Name": "Renmin University of China",
        "Professor Name": "PAN Dongyang",
        "Position": "Associate Professor - Department of Energy Economics",
        "Email": "Not available",
        "Keywords": "Energy Economics",
        "Data Link": "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"
    },
    {
        "University Name": "Renmin University of China",
        "Professor Name": "SUN Pin",
        "Position": "Assistant Professor, Distinguished Scholar - Department of Energy Economics",
        "Email": "Not available",
        "Keywords": "Energy Economics",
        "Data Link": "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/index.htm"
    },
    {
        "University Name": "Renmin University of China",
        "Professor Name": "HUANG Yanghua",
        "Position": "Assistant Professor, Distinguished Scholar - Department of Energy Economics",
        "Email": "Not available",
        "Keywords": "Energy Economics",
        "Data Link": "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/EnergyEconomics/sisuohuangyanghua/index.htm"
    },
    {
        "University Name": "Renmin University of China",
        "Professor Name": "QIN Ping",
        "Position": "Professor, Doctoral Tutor, Distinguished Scholar - Regional and Urban Economics",
        "Email": "Not available",
        "Keywords": "Environmental Economics, Regional Economics",
        "Data Link": "http://ae.ruc.edu.cn/home/People/Faculty/SortbyDepartment/UrbanEconomics/index.htm"
    },

    # ===== XIAMEN UNIVERSITY =====
    {
        "University Name": "Xiamen University",
        "Professor Name": "LIN Boqiang (Boqiang Lin)",
        "Position": "Chair Professor, Changjiang Scholar, Dean of China Institute for Studies in Energy Policy, #1 China #4 Global",
        "Email": "Not publicly listed",
        "Keywords": "Energy Economics and Policy, Environmental Sustainability, Renewable Energy, Climate Policy, Carbon markets",
        "Data Link": "https://sm.xmu.edu.cn/en/info/1247/3178.htm"
    },
    {
        "University Name": "Xiamen University",
        "Professor Name": "CHEN Ying",
        "Position": "Assistant Professor of Economics",
        "Email": "Not publicly listed",
        "Keywords": "Urban Economics, Environmental Economics",
        "Data Link": "https://yingnehc.com/"
    },
    {
        "University Name": "Xiamen University",
        "Professor Name": "BAI Peiwen",
        "Position": "Professor - China Center for Energy Economics Research",
        "Email": "Not available",
        "Keywords": "Energy Economics",
        "Data Link": "https://soe.xmu.edu.cn/english/"
    },
    {
        "University Name": "Xiamen University",
        "Professor Name": "CAI Weiyi",
        "Position": "Professor - China Center for Energy Economics Research",
        "Email": "Not available",
        "Keywords": "Energy Economics",
        "Data Link": "https://soe.xmu.edu.cn/english/"
    },
    {
        "University Name": "Xiamen University",
        "Professor Name": "CAI Jingjing",
        "Position": "Associate Professor",
        "Email": "Not available",
        "Keywords": "Economics",
        "Data Link": "https://soe.xmu.edu.cn/english/"
    },
    {
        "University Name": "Xiamen University",
        "Professor Name": "CAI Qingfeng",
        "Position": "Professor",
        "Email": "Not available",
        "Keywords": "Economics",
        "Data Link": "https://soe.xmu.edu.cn/english/"
    },
    {
        "University Name": "Xiamen University",
        "Professor Name": "CHEN Guifu",
        "Position": "Professor",
        "Email": "Not available",
        "Keywords": "Economics",
        "Data Link": "https://soe.xmu.edu.cn/english/"
    },

    # ===== TIANJIN UNIVERSITY =====
    {
        "University Name": "Tianjin University",
        "Professor Name": "ZHANG Zhongxiang (ZhongXiang Zhang)",
        "Position": "Founding Dean and Distinguished University Professor, Director China Academy of Energy Environmental Industrial Economics",
        "Email": "Available via institutional directory",
        "Keywords": "Energy Economics, Carbon Pricing and Markets, Climate Change Policy, Energy Price Reform, Low-carbon Economy, 400+ publications",
        "Data Link": "http://mysoe.tju.edu.cn/en/home.htm"
    },
    {
        "University Name": "Tianjin University",
        "Professor Name": "HU Wenhao",
        "Position": "Faculty Member - Ma Yinchu School of Economics",
        "Email": "Not available",
        "Keywords": "Economics",
        "Data Link": "https://edirc.repec.org/data/mytjucn.html"
    },
    {
        "University Name": "Tianjin University",
        "Professor Name": "JIN Wei",
        "Position": "Faculty Member - Ma Yinchu School of Economics",
        "Email": "Not available",
        "Keywords": "Economics",
        "Data Link": "https://edirc.repec.org/data/mytjucn.html"
    },
    {
        "University Name": "Tianjin University",
        "Professor Name": "JUNG Hanjoon Michael",
        "Position": "Faculty Member - Ma Yinchu School of Economics",
        "Email": "Not available",
        "Keywords": "Economics",
        "Data Link": "https://edirc.repec.org/data/mytjucn.html"
    },
    {
        "University Name": "Tianjin University",
        "Professor Name": "LI Wenbo",
        "Position": "Faculty Member - Ma Yinchu School of Economics",
        "Email": "Not available",
        "Keywords": "Economics",
        "Data Link": "https://edirc.repec.org/data/mytjucn.html"
    },
    {
        "University Name": "Tianjin University",
        "Professor Name": "LI Yangfan",
        "Position": "Faculty Member - Ma Yinchu School of Economics",
        "Email": "Not available",
        "Keywords": "Economics",
        "Data Link": "https://edirc.repec.org/data/mytjucn.html"
    },
    {
        "University Name": "Tianjin University",
        "Professor Name": "WANG Yizhi",
        "Position": "Assistant Professor - Ma Yinchu School of Economics",
        "Email": "Not available",
        "Keywords": "Economics",
        "Data Link": "https://sites.google.com/site/yizhiwang91/home"
    },
    {
        "University Name": "Tianjin University",
        "Professor Name": "YANG Shenshen",
        "Position": "Assistant Professor - Ma Yinchu School of Economics",
        "Email": "Not available",
        "Keywords": "Economics",
        "Data Link": "https://sites.google.com/view/shenshenyang"
    },
    {
        "University Name": "Tianjin University",
        "Professor Name": "YANG Yang",
        "Position": "Faculty Member - Ma Yinchu School of Economics",
        "Email": "Not available",
        "Keywords": "Economics",
        "Data Link": "https://mysoe.tju.edu.cn/info/1238/3326.htm"
    }
]

# Create DataFrame
df = pd.DataFrame(professors_data)

# Create Excel file with formatting
excel_file = '/Users/mac/Desktop/scrapper/Energy_Environmental_Economics_Professors_Complete.xlsx'

# Write to Excel
with pd.ExcelWriter(excel_file, engine='openpyxl') as writer:
    df.to_excel(writer, index=False, sheet_name='All Professors')

    # Get the workbook and worksheet
    workbook = writer.book
    worksheet = writer.sheets['All Professors']

    # Adjust column widths
    worksheet.column_dimensions['A'].width = 25  # University Name
    worksheet.column_dimensions['B'].width = 35  # Professor Name
    worksheet.column_dimensions['C'].width = 60  # Position
    worksheet.column_dimensions['D'].width = 35  # Email
    worksheet.column_dimensions['E'].width = 80  # Keywords
    worksheet.column_dimensions['F'].width = 80  # Data Link

    # Make header bold and centered
    from openpyxl.styles import Font, Alignment
    for cell in worksheet[1]:
        cell.font = Font(bold=True, size=11)
        cell.alignment = Alignment(horizontal='center', vertical='center')

print(f"Excel file created successfully: {excel_file}")
print(f"Total professors: {len(professors_data)}")
print(f"\nBreakdown by university:")
print(f"- Peking University: {sum(1 for p in professors_data if p['University Name'] == 'Peking University')}")
print(f"- Fudan University: {sum(1 for p in professors_data if p['University Name'] == 'Fudan University')}")
print(f"- Renmin University: {sum(1 for p in professors_data if p['University Name'] == 'Renmin University of China')}")
print(f"- Xiamen University: {sum(1 for p in professors_data if p['University Name'] == 'Xiamen University')}")
print(f"- Tianjin University: {sum(1 for p in professors_data if p['University Name'] == 'Tianjin University')}")
