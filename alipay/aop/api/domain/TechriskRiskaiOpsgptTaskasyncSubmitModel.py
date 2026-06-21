#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ChatMsg import ChatMsg
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TechriskRiskaiOpsgptTaskasyncSubmitModel(AlipayModel):
    agent_id: Optional[str] = None
    intention: Optional[ChatMsg] = None
    operator: Optional[str] = None
    task_source: Optional[str] = None
