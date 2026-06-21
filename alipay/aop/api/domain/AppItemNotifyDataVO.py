#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemDataDiffVO import AppItemDataDiffVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemNotifyDataVO(AlipayModel):
    after: Optional[AppItemDataDiffVO] = None
    before: Optional[AppItemDataDiffVO] = None
    event_type: Optional[str] = None
    source: Optional[str] = None
