#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalStoreVirtualstoreCreateModel(AlipayModel):
    channel: Optional[str] = None
    hdf_space_code: Optional[str] = None
    hdf_space_leader_code: Optional[str] = None
    hdf_space_user_name: Optional[str] = None
    hdf_subject_code: Optional[str] = None
    hdf_subject_name: Optional[str] = None
    hdf_subject_type: Optional[str] = None
    seller_id: Optional[str] = None
    status: Optional[str] = None
    store_code: Optional[str] = None
    store_name: Optional[str] = None
