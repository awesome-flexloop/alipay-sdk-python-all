#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAntdataassetsFixdataCreateModel(AlipayModel):
    end_date: Optional[str] = None
    guid: Optional[str] = None
    start_date: Optional[str] = None
