#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmOlsChatrecordQueryModel(AlipayModel):
    ccs_instance_id: Optional[str] = None
    id: Optional[str] = None
