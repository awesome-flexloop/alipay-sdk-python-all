#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentLifeaccountStatusSyncModel(AlipayModel):
    account_status: Optional[str] = None
    hdf_id_encrypted: Optional[str] = None
    public_id: Optional[str] = None
