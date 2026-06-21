#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpOweTaxInfo(AlipayModel):
    identify_number: Optional[str] = None
    issue_date: Optional[str] = None
    legal_person_name: Optional[str] = None
    manage_address: Optional[str] = None
    money: Optional[str] = None
    name: Optional[str] = None
    notice_type: Optional[str] = None
    taxes_organ: Optional[str] = None
    taxes_type: Optional[str] = None
