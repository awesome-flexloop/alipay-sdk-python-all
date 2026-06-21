#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ZftContactInfo import ZftContactInfo
from alipay.aop.api.domain.ZftDefaultSettleRule import ZftDefaultSettleRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCircularZftIndirectCreateModel(AlipayModel):
    binding_alipay_logon_id: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    contact_info: Optional[ZftContactInfo] = None
    default_settle_rule: Optional[ZftDefaultSettleRule] = None
    legal_cert_no: Optional[str] = None
    legal_name: Optional[str] = None
    scene_code: Optional[str] = None
