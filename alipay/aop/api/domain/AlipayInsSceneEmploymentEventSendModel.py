#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsLGBDomainEvent import InsLGBDomainEvent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneEmploymentEventSendModel(AlipayModel):
    channel: Optional[str] = None
    domain_event: Optional[InsLGBDomainEvent] = None
    out_biz_no: Optional[str] = None
    scene_code: Optional[str] = None
