#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalLargermodelFeedbackSendModel(AlipayModel):
    card_data: Optional[str] = None
    card_event: Optional[str] = None
    card_service: Optional[str] = None
    chat_id: Optional[str] = None
    close_cloud_escort_flag: Optional[str] = None
    feedback_ap: Optional[str] = None
    feedback_channel: Optional[str] = None
    feedback_class: Optional[str] = None
    feedback_input: Optional[str] = None
    feedback_select_content: Optional[str] = None
    feedback_tag: Optional[str] = None
    feedback_type: Optional[str] = None
    hospital_id: Optional[str] = None
    hospital_name: Optional[str] = None
    open_id: Optional[str] = None
    org_id: Optional[str] = None
    out_user_id: Optional[str] = None
    outer_user_type: Optional[str] = None
    session_id: Optional[str] = None
    ypz_id: Optional[str] = None
