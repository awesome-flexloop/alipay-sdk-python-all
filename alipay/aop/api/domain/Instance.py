#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Instance(AlipayModel):
    create_time: Optional[str] = None
    creator_id: Optional[str] = None
    description: Optional[str] = None
    external_id: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    status: Optional[str] = None
    update_time: Optional[str] = None
    updater_id: Optional[str] = None
