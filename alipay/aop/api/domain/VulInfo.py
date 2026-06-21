#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VulInfo(AlipayModel):
    attachment: Optional[str] = None
    business: Optional[str] = None
    coin: Optional[str] = None
    company: Optional[str] = None
    confirm_level: Optional[str] = None
    confirm_time: Optional[str] = None
    detail: Optional[str] = None
    fix_time: Optional[str] = None
    level: Optional[str] = None
    mobile_phone: Optional[str] = None
    name: Optional[str] = None
    nick: Optional[str] = None
    reject_reason: Optional[str] = None
    score: Optional[str] = None
    status: Optional[str] = None
    submit_time: Optional[str] = None
    type_sub_first_id: Optional[str] = None
    type_sub_first_name: Optional[str] = None
    type_sub_second_id: Optional[str] = None
    type_sub_second_name: Optional[str] = None
    url: Optional[str] = None
    vul_id: Optional[str] = None
