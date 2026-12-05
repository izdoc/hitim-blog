# Luyện thi Professional Scrum Master I (PSM I)

## 6 đề luyện tập tiếng Anh

Chế độ **Exam** chấm điểm sau khi nộp bài. Chế độ **Review** cho phép kiểm tra đáp án và xem giải thích ngay sau từng câu. Các đề này đếm thời gian đã làm và dùng mốc tự đánh giá 85%.

| Đề luyện tập | Số câu |
| --- | ---: |
| [Practice Test 1](de-1/) | 180 |
| [Practice Test 2](de-2/) | 181 |
| [Practice Test 3](de-3/) | 180 |
| [Practice Test 4](de-4/) | 181 |
| [Practice Test 5](de-5/) | 180 |
| [Practice Test 6](de-6/) | 100 |
| **Tổng cộng** | **1.002** |

## Ôn nhanh bằng tiếng Việt

Ôn Scrum bằng 24 câu tình huống tiếng Việt theo sáu nhóm chủ đề. Chọn một chủ đề, làm bốn câu rồi bấm **Chấm điểm** để xem đáp án và giải thích. Câu chọn nhiều đáp án được tính đúng khi anh chọn đủ các phương án đúng.

<div id="psm-quiz" hidden>
<label for="psm-topic">Chủ đề</label>
<select id="psm-topic"></select>
<form id="psm-practice"></form>
<p id="psm-result" role="status" tabindex="-1"></p>
</div>

<noscript>Bật JavaScript để làm bài và xem đáp án.</noscript>

## Các cặp cần nhớ

| Artifact | Commitment |
| --- | --- |
| Product Backlog | Product Goal |
| Sprint Backlog | Sprint Goal |
| Increment | Definition of Done |

## Tài liệu ôn tập

- [Scrum Guide](https://scrumguides.org/download)
- [Scrum Open trên Scrum.org](https://www.scrum.org/open-assessments/scrum-open)
- [Thông tin kỳ thi PSM I](https://www.scrum.org/assessments/professional-scrum-master-i-certification)

<script>
(() => {
    const topics = [["Accountabilities trong Scrum Team",[["Cả nhóm nhận việc qua nhiều kênh. Ai chịu trách nhiệm cuối cùng về việc sắp thứ tự các Product Backlog Items?",["Scrum Master","Product Owner","Developers","Stakeholders"],[1],"Product Owner chịu trách nhiệm về quản lý Product Backlog, bao gồm việc sắp thứ tự các item. Họ có thể giao việc này cho người khác và vẫn chịu trách nhiệm cuối cùng."],["Hệ thống trên môi trường thử nghiệm thường xuyên gián đoạn. Scrum Master nên làm gì?",["Hỗ trợ để nhóm gỡ trở ngại và phối hợp với các bên liên quan","Tự nhận và làm hết các việc kỹ thuật","Chuyển trách nhiệm Sprint Goal sang bộ phận hạ tầng"],[0],"Scrum Master giúp các trở ngại đối với tiến độ được tháo gỡ. Trong tình huống này, họ có thể giúp nhóm và bộ phận hạ tầng cùng xử lý vấn đề."],["Hai việc nào thuộc trách nhiệm của Developers? Chọn hai.",["Xác định thứ tự toàn bộ Product Backlog","Điều chỉnh kế hoạch hằng ngày hướng tới Sprint Goal","Quyết định hủy Sprint khi Sprint Goal lỗi thời","Tuân thủ Definition of Done"],[1,3],"Developers điều chỉnh kế hoạch hằng ngày và đảm bảo chất lượng bằng cách tuân thủ Definition of Done."],["Với một Scrum Team, ai chịu trách nhiệm tạo ra Increment có giá trị và hữu dụng mỗi Sprint?",["Chỉ Developers","Chỉ Product Owner","Toàn bộ Scrum Team"],[2],"Scrum Team chịu trách nhiệm chung cho Increment có giá trị và hữu dụng. Mỗi accountability trong nhóm có phần việc riêng để đạt kết quả đó."]]],["Empiricism và Scrum Values",[["Báo cáo cho thấy mọi việc đều đúng hạn, nhưng nhóm phát hiện bản tích hợp chưa chạy được. Hành động nào tăng transparency?",["Giữ trạng thái hiện tại đến cuối Sprint","Chỉ báo tình hình cho Scrum Master","Cập nhật trạng thái dựa trên kết quả tích hợp thực tế"],[2],"Transparency đòi hỏi thông tin phản ánh tình trạng thực tế để mọi người có cùng cơ sở kiểm tra và điều chỉnh."],["Trong hai Sprint liên tiếp, cuộc họp bàn giao kéo dài vì thiếu dữ liệu thử nghiệm. Cách nào thể hiện inspection và adaptation?",["Dựa vào số lần chậm, thử chuẩn bị dữ liệu sớm trong Sprint tới và xem lại kết quả","Ấn định tăng thời lượng mọi cuộc họp từ nay về sau","Đợi đủ ba tháng rồi mới trao đổi"],[0],"Nhóm dùng thông tin đã quan sát để thử một thay đổi, rồi kiểm tra kết quả. Đây là cách áp dụng inspect và adapt."],["Một Developer nêu rõ rủi ro trước khi quyết định dù ý kiến đó khó nghe. Scrum Values nào thể hiện rõ nhất? Chọn hai.",["Focus","Courage","Commitment","Openness"],[1,3],"Courage thể hiện qua việc dám nêu vấn đề khó. Openness thể hiện qua việc công khai trở ngại và rủi ro để cùng bàn."],["Sprint giảm rủi ro bằng việc nào?",["Cam kết toàn bộ phạm vi ngay từ Sprint đầu","Tạo các cơ hội kiểm tra và điều chỉnh đều đặn","Dồn phản hồi của người dùng đến khi dự án kết thúc"],[1],"Sprint giới hạn thời gian trước lần kiểm tra tiếp theo và tạo cơ hội học hỏi, điều chỉnh theo phản hồi."]]],["Sprint Planning và Daily Scrum",[["Trong Sprint Planning, câu hỏi nào làm rõ giá trị của Sprint sắp tới?",["Ai sẽ báo cáo tiến độ cho quản lý?","Có thể bỏ bớt tiêu chuẩn chất lượng nào?","Vì sao Sprint này có giá trị?"],[2],"Sprint Planning xem xét vì sao Sprint có giá trị, có thể hoàn thành việc gì và sẽ thực hiện như thế nào."],["Developers chọn dành Daily Scrum để xem những việc còn lại và sắp thứ tự xử lý theo Sprint Goal. Cách làm này có phù hợp không?",["Có, nếu buổi họp giúp kiểm tra tiến độ và điều chỉnh kế hoạch","Chỉ phù hợp khi Scrum Master chủ trì","Chỉ phù hợp khi từng người trả lời đúng ba câu hỏi cố định"],[0],"Developers có thể chọn cấu trúc Daily Scrum phù hợp. Mục đích là kiểm tra tiến độ hướng tới Sprint Goal và điều chỉnh Sprint Backlog khi cần."],["Nhóm phát hiện một item cần nhiều công hơn dự tính. Ai sẽ thương lượng lại phạm vi trong Sprint khi cần?",["Developers và Product Owner","Scrum Master và quản lý trực tiếp","Chỉ người đang làm item đó"],[0],"Khi biết thêm thông tin, Developers làm việc với Product Owner để làm rõ và thương lượng lại phạm vi trong khi bảo vệ Sprint Goal."],["Sprint Goal vẫn còn giá trị. Những điều nào đúng khi Sprint đang diễn ra? Chọn hai.",["Có thể hạ mức chất lượng để kịp hạn","Có thể làm rõ phạm vi với Product Owner khi biết thêm thông tin","Có thể thực hiện thay đổi làm Sprint Goal mất khả năng đạt được","Cần tránh thay đổi gây nguy hại cho Sprint Goal"],[1,3],"Trong Sprint, phạm vi có thể được làm rõ và thương lượng lại. Các thay đổi phải bảo vệ Sprint Goal và duy trì chất lượng."]]],["Sprint Review và Sprint Retrospective",[["Thị trường thay đổi trong Sprint. Ở Sprint Review, nhóm nên làm gì với stakeholders?",["Chỉ trình chiếu các màn hình đã hoàn thành","Xem kết quả, thảo luận thay đổi của thị trường và điều chỉnh hướng đi nếu cần","Dùng thời gian để đánh giá năng lực từng người"],[1],"Sprint Review là buổi làm việc để kiểm tra kết quả Sprint, xem bối cảnh thay đổi và xác định các điều chỉnh tiếp theo."],["Nhóm thường phát hiện lỗi tích hợp vào ngày cuối Sprint. Nên dùng sự kiện nào để xem xét cách làm việc và lập kế hoạch cải thiện?",["Sprint Retrospective","Daily Scrum","Sprint Planning"],[0],"Sprint Retrospective giúp Scrum Team xem lại cách làm việc và lập kế hoạch tăng chất lượng, hiệu quả."],["Một Increment đã đạt Definition of Done hai ngày trước Sprint Review. Nhóm có thể phát hành khi có lý do phù hợp không?",["Chỉ khi dời Sprint Review lên sớm","Chỉ khi Sprint kế tiếp đã bắt đầu","Có, Increment có thể được đưa tới stakeholders trước khi Sprint kết thúc"],[2],"Increment có thể được phát hành trước khi Sprint kết thúc. Sprint Review là dịp kiểm tra kết quả và điều chỉnh hướng đi."],["Khi kết thúc Retrospective, nhóm đã tìm ra một thay đổi quan trọng. Bước tiếp theo phù hợp là gì?",["Chờ tới Retrospective tháng sau mới xem xét","Thực hiện sớm. Có thể đưa việc này vào Sprint Backlog của Sprint kế tiếp","Ghi nhận rồi giao toàn bộ việc cải thiện cho Scrum Master"],[1],"Các cải tiến có tác động cao nên được xử lý sớm. Scrum Team có thể đưa chúng vào Sprint Backlog của Sprint kế tiếp."]]],["Artifacts và commitments",[["Nhóm phát triển công cụ tra cứu nội bộ. Product Goal thuộc về artifact nào?",["Product Backlog","Sprint Backlog","Increment"],[0],"Product Goal là commitment của Product Backlog, mô tả một trạng thái tương lai của sản phẩm để nhóm hướng tới."],["Vào ngày cuối Sprint, tính năng tìm kiếm đã viết xong nhưng chưa đáp ứng kiểm thử theo Definition of Done. Xử lý thế nào?",["Phát hành nếu Product Owner đồng ý","Đưa item về Product Backlog để xem xét sau","Đưa vào Increment và bổ sung kiểm thử vào Sprint tới"],[1],"Item chưa đạt Definition of Done chưa thuộc Increment. Item quay lại Product Backlog để được xem xét trong tương lai."],["Sprint Backlog gồm những phần nào? Chọn ba.",["Sprint Goal","Các Product Backlog Items được chọn cho Sprint","Definition of Done","Kế hoạch hành động để tạo Increment"],[0,1,3],"Sprint Backlog thể hiện vì sao Sprint có giá trị, việc nào được chọn và Developers dự định thực hiện ra sao."],["Ba Scrum Team làm cùng một sản phẩm. Họ cần phối hợp thế nào về Definition of Done?",["Áp dụng ba tiêu chuẩn riêng và chỉ đối chiếu khi phát hành","Chọn tiêu chuẩn của nhóm hoàn thành đầu tiên","Cùng xác định và tuân thủ một Definition of Done"],[2],"Khi nhiều Scrum Team làm một sản phẩm, họ cần cùng xác định và tuân thủ một Definition of Done cho sản phẩm đó."]]],["Tình huống tổng hợp",[["Trong Sprint, một thay đổi pháp lý khiến Sprint Goal không còn giá trị. Ai có thẩm quyền hủy Sprint?",["Developers","Product Owner","Scrum Master"],[1],"Product Owner có thẩm quyền hủy Sprint nếu Sprint Goal trở nên lỗi thời."],["Stakeholder muốn chen một báo cáo vào Sprint. Nhóm vẫn có thể đạt Sprint Goal nếu thay đổi phạm vi. Cách xử lý phù hợp là gì?",["Stakeholder thêm item trực tiếp vào Sprint Backlog","Buộc giữ nguyên toàn bộ phạm vi đã chọn","Product Owner và Developers trao đổi về ưu tiên và thương lượng lại phạm vi"],[2],"Product Owner làm rõ giá trị và ưu tiên. Developers cùng Product Owner thương lượng phạm vi khi cần, hướng tới Sprint Goal."],["Khi chia một nhóm lớn thành các Scrum Team cùng phát triển một sản phẩm, họ nên chia sẻ gì? Chọn ba.",["Một Product Owner","Một Sprint Backlog","Một Product Backlog","Một Product Goal"],[0,2,3],"Các nhóm cùng sản phẩm chia sẻ Product Owner, Product Backlog và Product Goal. Mỗi nhóm lập Sprint Backlog của mình."],["Scrum Team dùng velocity để lập kế hoạch nội bộ. Quản lý muốn so velocity của hai nhóm để xếp hạng. Scrum Master nên phản hồi thế nào?",["Giúp quản lý hiểu cách mỗi nhóm ước lượng và hướng cuộc trao đổi về giá trị và kết quả sản phẩm","Quy đổi mọi điểm của hai đội về giờ để xếp hạng","Đề nghị tăng điểm cho nhóm có ít thành viên hơn"],[0],"Cách ước lượng phụ thuộc vào nhóm và bối cảnh. Quan sát kết quả, chất lượng và giá trị giúp các bên thảo luận dựa trên dữ liệu có ý nghĩa hơn."]]]];
    const topicSelect = document.getElementById('psm-topic');
    const form = document.getElementById('psm-practice');
    const result = document.getElementById('psm-result');
    const text = (tag, value) => {
        const node = document.createElement(tag);
        node.textContent = value;
        return node;
    };

    function render() {
        const questions = topics[Number(topicSelect.value)][1];
        result.textContent = '';
        form.replaceChildren();

        questions.forEach(([question, options, key], index) => {
            const field = document.createElement('fieldset');
            field.style.marginBlock = '1rem';
            field.append(text('legend', (index + 1) + '. ' + question));

            options.forEach((option, optionIndex) => {
                const label = document.createElement('label');
                label.style.display = 'block';
                const input = document.createElement('input');
                input.type = key.length > 1 ? 'checkbox' : 'radio';
                input.name = 'question-' + index;
                input.value = optionIndex;
                label.append(input, ' ' + option);
                field.append(label);
            });

            const feedback = text('p', '');
            feedback.hidden = true;
            feedback.dataset.feedback = '';
            field.append(feedback);
            form.append(field);
        });

        const submit = text('button', 'Chấm điểm');
        submit.type = 'submit';
        const reset = text('button', 'Làm lại');
        reset.type = 'button';
        reset.addEventListener('click', () => {
            render();
            form.querySelector('input').focus();
        });
        form.append(submit, ' ', reset);
    }

    topics.forEach(([name], index) => {
        const option = text('option', name);
        option.value = index;
        topicSelect.append(option);
    });
    topicSelect.addEventListener('change', render);

    form.addEventListener('submit', event => {
        event.preventDefault();
        const questions = topics[Number(topicSelect.value)][1];
        const fields = Array.from(form.querySelectorAll('fieldset'));
        const selections = fields.map(field =>
            Array.from(field.querySelectorAll('input:checked'), input => Number(input.value))
        );
        const firstEmpty = selections.findIndex(selection => selection.length === 0);
        if (firstEmpty >= 0) {
            result.textContent = 'Anh còn câu chưa trả lời.';
            fields[firstEmpty].querySelector('input').focus();
            return;
        }

        let correct = 0;
        questions.forEach(([, options, key, explanation], index) => {
            const selection = selections[index];
            const matches = selection.length === key.length && key.every((option, i) => selection[i] === option);
            correct += Number(matches);
            const feedback = fields[index].querySelector('[data-feedback]');
            feedback.replaceChildren(
                text('strong', matches ? 'Đúng. ' : 'Chưa đúng. '),
                'Đáp án đúng gồm ' + key.map(i => options[i]).join(' / ') + '. ' + explanation
            );
            feedback.hidden = false;
        });
        result.textContent = 'Anh trả lời đúng ' + correct + '/' + questions.length + ' câu.';
        result.focus();
    });

    form.addEventListener('change', () => {
        result.textContent = '';
        form.querySelectorAll('[data-feedback]').forEach(feedback => { feedback.hidden = true; });
    });
    render();
    document.getElementById('psm-quiz').hidden = false;
})();
</script>
