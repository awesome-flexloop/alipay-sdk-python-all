#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RealAmountRatioIncentiveRule import RealAmountRatioIncentiveRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaoKeTaskTemplateInfoDTO(AlipayModel):
    applet_id: Optional[str] = None
    creator_uid: Optional[str] = None
    funder_id: Optional[str] = None
    funder_type: Optional[str] = None
    incentive: Optional[str] = None
    incentive_mode: Optional[str] = None
    incentive_rule: Optional[RealAmountRatioIncentiveRule] = None
    max_receive_num: Optional[str] = None
    organizer_id: Optional[str] = None
    organizer_type: Optional[str] = None
    owner_pid: Optional[str] = None
    status: Optional[str] = None
    task_desc: Optional[str] = None
    task_end_time: Optional[str] = None
    task_name: Optional[str] = None
    task_start_time: Optional[str] = None
    task_template_id: Optional[str] = None
    task_type: Optional[str] = None
