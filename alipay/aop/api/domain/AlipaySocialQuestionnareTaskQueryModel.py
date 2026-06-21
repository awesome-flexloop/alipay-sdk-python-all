#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialQuestionnareTaskQueryModel(AlipayModel):
    channel_type: Optional[str] = None
    ext_info: Optional[str] = None
    qstn_id: Optional[str] = None
