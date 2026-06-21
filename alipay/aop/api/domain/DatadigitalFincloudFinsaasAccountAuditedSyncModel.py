#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasAccountAuditedSyncModel(AlipayModel):
    bank_cards_number: Optional[str] = None
    biz_token: Optional[str] = None
    gmt_audited: Optional[str] = None
