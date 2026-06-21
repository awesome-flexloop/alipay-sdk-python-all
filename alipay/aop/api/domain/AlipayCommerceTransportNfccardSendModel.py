#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportNfccardSendModel(AlipayModel):
    card_issuer_pid: Optional[str] = None
    card_no: Optional[str] = None
    card_status: Optional[str] = None
    card_type: Optional[str] = None
    ext_info: Optional[str] = None
    issue_org_no: Optional[str] = None
    open_id: Optional[str] = None
    sign_status: Optional[str] = None
    sign_time: Optional[str] = None
    unsign_time: Optional[str] = None
    withhold_agreement_no: Optional[str] = None
