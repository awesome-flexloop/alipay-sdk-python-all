#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceRecordCatRequest(AlipayModel):
    cat_name: Optional[str] = None
    first_cat: Optional[str] = None
    fourth_cat: Optional[str] = None
    instence_code: Optional[str] = None
    second_cat: Optional[str] = None
    third_cat: Optional[str] = None
