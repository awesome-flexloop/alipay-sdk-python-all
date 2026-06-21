#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTerminalEdgecloudHeyagentCommandSendModel(AlipayModel):
    agent_id: Optional[str] = None
    command: Optional[str] = None
    open_id: Optional[str] = None
    target: Optional[str] = None
    uid: Optional[str] = None
    utdid: Optional[str] = None
