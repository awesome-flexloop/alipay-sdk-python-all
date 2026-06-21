#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Template import Template
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicMessageSingleSendModel(AlipayModel):
    template: Optional[Template] = None
    to_open_id: Optional[str] = None
    to_user_id: Optional[str] = None
