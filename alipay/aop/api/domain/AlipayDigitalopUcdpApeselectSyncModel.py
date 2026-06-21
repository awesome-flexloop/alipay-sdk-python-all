#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ApeSelect import ApeSelect
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalopUcdpApeselectSyncModel(AlipayModel):
    project_id: Optional[str] = None
    select_list: Optional[ApeSelect] = None
