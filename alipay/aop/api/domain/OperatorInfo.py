#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OperatorInfo(AlipayModel):
    operator_cert_indate: Optional[str] = None
    operator_cert_no: Optional[str] = None
    operator_cert_pic_back: Optional[str] = None
    operator_cert_pic_front: Optional[str] = None
    operator_cert_type: Optional[str] = None
    operator_name: Optional[str] = None
