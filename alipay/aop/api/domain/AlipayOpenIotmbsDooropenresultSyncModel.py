#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotmbsDooropenresultSyncModel(AlipayModel):
    dev_id: Optional[str] = None
    door_state: Optional[str] = None
    project_id: Optional[str] = None
    request_id: Optional[str] = None
