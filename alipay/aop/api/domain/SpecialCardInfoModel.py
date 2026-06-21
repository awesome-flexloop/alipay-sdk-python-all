#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpecialCardInfoModel(AlipayModel):
    action_link: Optional[str] = None
    action_name: Optional[str] = None
    card_business_types_full_name: Optional[str] = None
    card_business_types_key: Optional[str] = None
    card_desc: Optional[str] = None
    card_no: Optional[str] = None
    card_title: Optional[str] = None
    card_type: Optional[str] = None
    code_status: Optional[str] = None
    effective_dentification_types: Optional[str] = None
    image_url: Optional[str] = None
