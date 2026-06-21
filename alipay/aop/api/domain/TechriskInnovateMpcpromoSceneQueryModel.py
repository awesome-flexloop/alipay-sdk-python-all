#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TechriskInnovateMpcpromoSceneQueryModel(AlipayModel):
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    position_code: Optional[str] = None
    scene_id: Optional[str] = None
