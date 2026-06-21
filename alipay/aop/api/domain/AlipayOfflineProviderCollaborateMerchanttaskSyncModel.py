#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderCollaborateMerchanttaskSyncModel(AlipayModel):
    leads_change_reason: Optional[str] = None
    leads_status_change_date: Optional[str] = None
    merchant_leads_status: Optional[str] = None
    out_merchant_id: Optional[str] = None
    task_id: Optional[str] = None
