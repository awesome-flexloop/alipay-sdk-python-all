#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KbAdvertContentPasswordModify import KbAdvertContentPasswordModify
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbAdvertSpecialAdvContentRequest(AlipayModel):
    content_password_modify: Optional[KbAdvertContentPasswordModify] = None
    content_type: Optional[str] = None
