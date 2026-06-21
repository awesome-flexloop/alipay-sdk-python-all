#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LegalAIChatHistory import LegalAIChatHistory
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAlusdpChatQueryModel(AlipayModel):
    beam_width: Optional[str] = None
    chain_name: Optional[str] = None
    history: Optional[List[LegalAIChatHistory]] = None
    query: Optional[str] = None
    scene_name: Optional[str] = None
    temperature: Optional[str] = None
    top_k: Optional[str] = None
    top_p: Optional[str] = None
