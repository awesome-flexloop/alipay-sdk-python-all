#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SignRecordLogVO import SignRecordLogVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignRecordVO(AlipayModel):
    agreement_id: Optional[str] = None
    log_vos: Optional[List[SignRecordLogVO]] = None
    out_sign_no: Optional[str] = None
    product_cd: Optional[str] = None
    status: Optional[str] = None
