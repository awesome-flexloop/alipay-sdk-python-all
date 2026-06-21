#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PlatformPlusRegisterInfo(AlipayModel):
    write_off_address: Optional[str] = None
    write_off_code: Optional[str] = None
    write_off_doctor: Optional[str] = None
    write_off_section: Optional[str] = None
    write_off_status: Optional[str] = None
    write_off_time: Optional[str] = None
