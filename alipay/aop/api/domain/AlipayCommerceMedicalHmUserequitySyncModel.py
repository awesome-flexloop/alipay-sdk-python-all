#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHmUserequitySyncModel(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    company_account: Optional[str] = None
    equity_package_code: Optional[str] = None
    out_biz_serial_no: Optional[str] = None
    out_user_id: Optional[str] = None
    project_tag: Optional[str] = None
    tel_no: Optional[str] = None
    user_name: Optional[str] = None
