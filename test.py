num_list = [0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9,
                0.95, 1]
data = []
for h_num in num_list:
    m_data = []
    for m_num in num_list:
        if (h_num + m_num) <= 1:
            l_num = 1 - h_num - m_num
            l_num = round(l_num, 2)
            sc = 0.25*h_num+0.188*m_num+0.125*l_num
            m_data.append(sc)

    data.append(m_data)

print(data)