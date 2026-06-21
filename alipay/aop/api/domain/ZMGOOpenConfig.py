#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZMGOOpenConfig(AlipayModel):
    apply_button_desc: Optional[str] = None
    appoint_date: Optional[str] = None
    card_color_scheme: Optional[str] = None
    custom_open_tip_list: Optional[str] = None
    custom_open_tips: Optional[str] = None
    freeze_amount: Optional[str] = None
    min_sign_interval: Optional[str] = None
    period_mode: Optional[str] = None
    period_time: Optional[str] = None
    show_sign_success_page: Optional[str] = None
    sign_again_schema: Optional[str] = None
    sign_success_task_button_desc: Optional[str] = None
    support_expire_deferral: Optional[str] = None
