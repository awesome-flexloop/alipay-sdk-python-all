#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntlawSignOperator(AlipayModel):
    cert_type: Optional[str] = None
    operator_cert_no: Optional[str] = None
    operator_name: Optional[str] = None
    operator_uid: Optional[str] = None
    sign_operator_type: Optional[str] = None
