#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerversionBetaConfirmModel(AlipayModel):
    app_origin: Optional[str] = None
    memo: Optional[str] = None
    mini_app_id: Optional[str] = None
    operate: Optional[str] = None
    pid: Optional[str] = None
    plugin_id: Optional[str] = None
