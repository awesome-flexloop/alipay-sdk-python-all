#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerRelationconfigModifyModel(AlipayModel):
    app_origin: Optional[str] = None
    dev_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    operate_id: Optional[str] = None
    un_limited: Optional[str] = None
    white_list: Optional[str] = None
