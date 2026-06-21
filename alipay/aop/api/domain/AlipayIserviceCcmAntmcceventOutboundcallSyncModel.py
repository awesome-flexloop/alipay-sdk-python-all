#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmAntmcceventOutboundcallSyncModel(AlipayModel):
    data: Optional[str] = None
    env_id: Optional[str] = None
    event_timestamp: Optional[str] = None
    id: Optional[str] = None
    im_app_id: Optional[str] = None
    service_channel: Optional[str] = None
    source: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    type: Optional[str] = None
