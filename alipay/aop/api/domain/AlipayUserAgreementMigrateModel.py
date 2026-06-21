#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAgreementMigrateModel(AlipayModel):
    agreement_no: Optional[str] = None
    target_app_id: Optional[str] = None
    target_invoke_app_id: Optional[str] = None
    target_partner_id: Optional[str] = None
