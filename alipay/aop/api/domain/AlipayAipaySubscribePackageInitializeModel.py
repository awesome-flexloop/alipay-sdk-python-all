#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAipaySubscribePackageInitializeModel(AlipayModel):
    agent_id: Optional[str] = None
    agent_name: Optional[str] = None
    channel: Optional[str] = None
    plan_id: Optional[str] = None
    uuid: Optional[str] = None
