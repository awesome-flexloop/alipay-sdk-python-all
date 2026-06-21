#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PunishBreakInfo(AlipayModel):
    business_entity: Optional[str] = None
    card_num: Optional[str] = None
    case_code: Optional[str] = None
    court_name: Optional[str] = None
    disrupt_type_name: Optional[str] = None
    duty: Optional[str] = None
    gist_id: Optional[str] = None
    gist_unit: Optional[str] = None
    name: Optional[str] = None
    performance: Optional[str] = None
    performed_part: Optional[str] = None
    province: Optional[str] = None
    publish_date: Optional[str] = None
    reg_case_date: Optional[str] = None
    trpe: Optional[str] = None
    type: Optional[str] = None
    un_perform_part: Optional[str] = None
