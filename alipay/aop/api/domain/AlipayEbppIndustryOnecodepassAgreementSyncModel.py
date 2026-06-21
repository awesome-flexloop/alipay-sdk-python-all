#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryOnecodepassAgreementSyncModel(AlipayModel):
    agreement_no: Optional[str] = None
    agreement_type: Optional[str] = None
    cert_type: Optional[str] = None
    open_id: Optional[str] = None
    status: Optional[str] = None
    status_code: Optional[str] = None
    status_msg: Optional[str] = None
    sync_action: Optional[str] = None
    uid: Optional[str] = None
