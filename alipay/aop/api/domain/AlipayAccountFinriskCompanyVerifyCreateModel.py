#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAccountFinriskCompanyVerifyCreateModel(AlipayModel):
    app: Optional[str] = None
    param: Optional[str] = None
    request_id: Optional[str] = None
    scene_id: Optional[str] = None
    tnt_inst_id: Optional[str] = None
