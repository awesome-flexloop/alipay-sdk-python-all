#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GiftBatchInfo import GiftBatchInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentCommercialInteractivecoreGamestartSyncModel(AlipayModel):
    biz_token: Optional[str] = None
    gift_batch_info: Optional[List[GiftBatchInfo]] = None
    msg_id: Optional[str] = None
    ts: Optional[str] = None
