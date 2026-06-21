#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHmUserskipQueryModel(AlipayModel):
    channel: Optional[str] = None
    equity_code: Optional[str] = None
    equity_package_code: Optional[str] = None
    hmuid: Optional[str] = None
    out_biz_serial_no: Optional[str] = None
    project_tag: Optional[str] = None
    tel_no: Optional[str] = None
