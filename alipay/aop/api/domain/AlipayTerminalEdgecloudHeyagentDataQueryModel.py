#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTerminalEdgecloudHeyagentDataQueryModel(AlipayModel):
    agent_id: Optional[str] = None
    data_type: Optional[str] = None
    open_id: Optional[str] = None
    uid: Optional[str] = None
    utdid: Optional[str] = None
