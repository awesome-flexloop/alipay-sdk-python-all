#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DialogueKeyWord import DialogueKeyWord
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HitDialogue(AlipayModel):
    key_words: Optional[List[DialogueKeyWord]] = None
    pid: Optional[str] = None
