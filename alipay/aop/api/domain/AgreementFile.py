#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgreementFile(AlipayModel):
    agreement_no: Optional[str] = None
    contract_no: Optional[str] = None
    file_id: Optional[str] = None
    sign_status: Optional[str] = None
    sign_time: Optional[str] = None
    type: Optional[str] = None
