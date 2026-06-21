#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SchoolCardInfo(AlipayModel):
    alipay_card_no: Optional[str] = None
    auth_type: Optional[str] = None
    campus_no: Optional[str] = None
    card_type: Optional[str] = None
    create_time: Optional[str] = None
    display_code_type: Optional[str] = None
    name: Optional[str] = None
    open_id: Optional[str] = None
    physical_card_number: Optional[str] = None
    school_id: Optional[str] = None
    school_name: Optional[str] = None
    school_stdcode: Optional[str] = None
    short_code: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
