#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CarfinPreMortgageFile import CarfinPreMortgageFile
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarfinPreMortgageInfo(AlipayModel):
    approve_file_list: Optional[List[CarfinPreMortgageFile]] = None
    channel: Optional[str] = None
