/** @odoo-module **/

import publicWidget from "@web/legacy/js/public/public_widget";

publicWidget.registry.PersonalityTest = publicWidget.Widget.extend({
    selector: '#personality_test_form',
    events: {
        'change .personality-score-input': '_onSelectionChange',
    },

    start: function () {
        this._updateProgress();
        this._startTimer(15 * 60); // 15 minutes in seconds
        return this._super.apply(this, arguments);
    },

    _startTimer: function (duration) {
        let timer = duration, minutes, seconds;
        const display = $('#timer_display');
        const self = this;

        const countdown = setInterval(function () {
            minutes = parseInt(timer / 60, 10);
            seconds = parseInt(timer % 60, 10);

            minutes = minutes < 10 ? "0" + minutes : minutes;
            seconds = seconds < 10 ? "0" + seconds : seconds;

            display.text(minutes + ":" + seconds);

            if (--timer < 0) {
                clearInterval(countdown);
                self._autoSubmit();
            }
        }, 1000);
    },

    _autoSubmit: function () {
        // Fill unanswered questions with a neutral value (3) before auto-submitting
        this.$('.question-block:not(.answered)').each(function () {
            $(this).find('input[value="3"]').prop('checked', true);
        });
        this.$('#personality_test_form').submit();
    },

    _onSelectionChange: function (ev) {
        const $questionBlock = $(ev.currentTarget).closest('.question-block');
        $questionBlock.addClass('answered');
        this._updateProgress();
    },

    _updateProgress: function () {
        const totalQuestions = this.$('.question-block').length;
        const answeredQuestions = this.$('.personality-score-input:checked').length;
        const progressPercentage = (answeredQuestions / totalQuestions) * 100;

        $('#personality_progress').css('width', progressPercentage + '%')
            .attr('aria-valuenow', progressPercentage);

        if (answeredQuestions === totalQuestions) {
            $('#btn_submit_test').removeClass('disabled').prop('disabled', false);
            $('#submission_warning').addClass('d-none');
        } else {
            $('#btn_submit_test').addClass('disabled').prop('disabled', true);
            $('#submission_warning').removeClass('d-none');
        }
    },
});
