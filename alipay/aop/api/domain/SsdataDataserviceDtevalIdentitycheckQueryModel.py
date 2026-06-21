#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SsdataDataserviceDtevalIdentitycheckQueryModel(AlipayModel):
    biz_no: Optional[str] = None
    col_cert_no: Optional[str] = None
    col_mobile: Optional[str] = None
    col_user_name: Optional[str] = None
    ext_map: Optional[str] = None
    real_cert_no: Optional[str] = None
    real_mobile: Optional[str] = None
    real_user_name: Optional[str] = None
