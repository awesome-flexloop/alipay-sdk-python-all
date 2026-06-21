#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ServiceModelContext import ServiceModelContext
from alipay.aop.api.domain.SyncVoiceVO import SyncVoiceVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotVoicemodelSyncvoiceSendModel(AlipayModel):
    context: Optional[ServiceModelContext] = None
    sync_data: Optional[SyncVoiceVO] = None
