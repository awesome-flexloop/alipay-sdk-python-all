#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHmUserequityQueryModel(AlipayModel):
    equity_basics_code: Optional[str] = None
    equity_package_code: Optional[str] = None
    out_biz_serial_no: Optional[str] = None
    out_user_id: Optional[str] = None
    project_tag: Optional[str] = None
    user_id: Optional[str] = None
