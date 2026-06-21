#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DialogueProcess import DialogueProcess
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ParamValidateTest(AlipayModel):
    test: Optional[DialogueProcess] = None
