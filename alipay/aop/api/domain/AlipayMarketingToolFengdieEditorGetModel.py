#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingToolFengdieEditorGetModel(AlipayModel):
    activity_id: Optional[str] = None
    operator: Optional[str] = None
    redirect_url: Optional[str] = None
    space_id: Optional[str] = None
