#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VerifiedInfo(AlipayModel):
    application_no: Optional[str] = None
    ext_info: Optional[str] = None
    note: Optional[str] = None
    remark: Optional[str] = None
    status: Optional[str] = None
    verified_by: Optional[str] = None
    verify_date_time: Optional[str] = None
