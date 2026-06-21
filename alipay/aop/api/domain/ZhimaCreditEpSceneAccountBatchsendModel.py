#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpSceneAccountBatchsendModel(AlipayModel):
    label_scene_code: Optional[str] = None
    sync_list: Optional[str] = None
