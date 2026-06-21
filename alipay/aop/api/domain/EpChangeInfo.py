#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpChangeInfo(AlipayModel):
    change_field_code: Optional[str] = None
    change_field_desc: Optional[str] = None
    change_type: Optional[str] = None
    new_value: Optional[str] = None
    old_value: Optional[str] = None
    source: Optional[str] = None
