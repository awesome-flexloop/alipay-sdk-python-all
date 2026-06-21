#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIndirectZftUpgradeModel(AlipayModel):
    additional_cert_image: Optional[str] = None
    additional_cert_no: Optional[str] = None
    additional_cert_type: Optional[str] = None
    smid: Optional[str] = None
