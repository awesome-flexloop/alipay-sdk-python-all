#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PetPicData import PetPicData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PetProfile(AlipayModel):
    algorithm_pet_species_code: Optional[str] = None
    coat_color: Optional[str] = None
    doc_complete: Optional[str] = None
    doc_status: Optional[str] = None
    identify_id: Optional[str] = None
    nose_print_id: Optional[str] = None
    nose_print_last_upload_time: Optional[str] = None
    pet_birthday: Optional[str] = None
    pet_edit: Optional[str] = None
    pet_gender: Optional[str] = None
    pet_id: Optional[str] = None
    pet_nick: Optional[str] = None
    pet_no_baby: Optional[str] = None
    pet_pic_param_list: Optional[List[PetPicData]] = None
    pet_species: Optional[str] = None
    pet_species_code: Optional[str] = None
    pet_type: Optional[str] = None
    policy_status: Optional[str] = None
