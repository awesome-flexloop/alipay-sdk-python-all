#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RealAmountRatioIncentiveRule import RealAmountRatioIncentiveRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCommonTasktemplateCreateormodifyModel(AlipayModel):
    applet_id: Optional[str] = None
    create_biz_no: Optional[str] = None
    funder_id: Optional[str] = None
    incentive_rule: Optional[RealAmountRatioIncentiveRule] = None
    max_receive_num: Optional[str] = None
    merchant_pid: Optional[str] = None
    operate_open_id: Optional[str] = None
    operate_user_id: Optional[str] = None
    organizer_id: Optional[str] = None
    organizer_name: Optional[str] = None
    pre_content: Optional[str] = None
    show_name: Optional[str] = None
    show_picture: Optional[str] = None
    show_public: Optional[str] = None
    task_desc: Optional[str] = None
    task_detail_url: Optional[str] = None
    task_end_time: Optional[str] = None
    task_name: Optional[str] = None
    task_start_time: Optional[str] = None
    task_template_id: Optional[str] = None
