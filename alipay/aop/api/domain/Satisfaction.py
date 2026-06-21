#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Satisfaction(AlipayModel):
    agent_alipay_uid: Optional[str] = None
    agent_new_old_type: Optional[str] = None
    agent_nickname: Optional[str] = None
    agent_real_name: Optional[str] = None
    agent_skill_group: Optional[str] = None
    ai_assistant_score: Optional[str] = None
    appraise_id: Optional[str] = None
    appraise_question_cnt: Optional[str] = None
    appraise_result: Optional[str] = None
    appraise_trigger_time: Optional[str] = None
    appraise_type_name: Optional[str] = None
    avg_response_length: Optional[str] = None
    business_name: Optional[str] = None
    business_name_level_2: Optional[str] = None
    call_in_user_type: Optional[str] = None
    cat_name_level_1: Optional[str] = None
    cat_name_level_2: Optional[str] = None
    cat_name_level_3: Optional[str] = None
    close_case_length: Optional[str] = None
    close_ticket_type: Optional[str] = None
    entry_difficulty_score: Optional[str] = None
    first_response_length: Optional[str] = None
    grasp_score: Optional[str] = None
    is_discontinue: Optional[str] = None
    is_solved: Optional[str] = None
    is_submitted: Optional[str] = None
    manual_service_score: Optional[str] = None
    order_id: Optional[str] = None
    origin_session_id_ant: Optional[str] = None
    other_adv: Optional[str] = None
    overall_score: Optional[str] = None
    process_speed_score: Optional[str] = None
    queue_length: Optional[str] = None
    report_date: Optional[str] = None
    self_service_score: Optional[str] = None
    service_attitude_score: Optional[str] = None
    service_channel: Optional[str] = None
    session_id_ant: Optional[str] = None
    session_id_hello: Optional[str] = None
    session_type: Optional[str] = None
    solution_score: Optional[str] = None
    sub_channel: Optional[str] = None
    user_guid: Optional[str] = None
    user_phone: Optional[str] = None
