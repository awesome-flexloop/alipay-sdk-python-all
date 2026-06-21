#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignRecordLogVO(AlipayModel):
    s_version: Optional[str] = None
    status: Optional[str] = None
    trans_date: Optional[str] = None
