#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MpcItemVO import MpcItemVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TechriskInnovateMpcpromoItemSyncModel(AlipayModel):
    auth_app_id: Optional[str] = None
    item_list: Optional[List[MpcItemVO]] = None
