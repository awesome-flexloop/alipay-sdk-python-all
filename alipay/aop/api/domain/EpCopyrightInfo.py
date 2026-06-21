#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpCopyrightInfo(AlipayModel):
    copyright_holder: Optional[str] = None
    czwcrq: Optional[str] = None
    flh: Optional[str] = None
    nationality: Optional[str] = None
    proclamation_date: Optional[str] = None
    proclamation_type: Optional[str] = None
    register_date: Optional[str] = None
    register_number: Optional[str] = None
    rjzzqdjh: Optional[str] = None
    scfbrq: Optional[str] = None
    serial_number: Optional[str] = None
    software_abbreviation_name: Optional[str] = None
    software_full_name: Optional[str] = None
    software_name: Optional[str] = None
    version_number: Optional[str] = None
    work_name: Optional[str] = None
    zplb: Optional[str] = None
